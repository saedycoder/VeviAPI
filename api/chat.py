from fastapi import APIRouter, Depends, HTTPException
from fastapi.responses import StreamingResponse
from sqlalchemy.orm import Session
import time
import json
import httpx
import logging
from typing import Optional, Tuple, AsyncGenerator
from datetime import datetime

from database import get_db, ApiKey, ApiRequest, Model, Provider, User
from api.schemas import ChatCompletionRequest
from api.security import validate_api_key

# 配置日志
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

router = APIRouter()

def deduct_user_balance(db: Session, user_id: int, cost: float) -> bool:
    """扣除用户余额的独立函数，使用数据库锁确保一致性"""
    try:
        # 使用with_for_update()锁定用户记录，防止并发问题
        user = db.query(User).filter(User.id == user_id).with_for_update().first()
        if not user:
            logger.error(f"用户 {user_id} 不存在")
            return False
        
        old_balance = user.balance
        if old_balance < cost:
            logger.error(f"用户 {user_id} 余额不足: {old_balance} < {cost}")
            return False
        
        user.balance = max(0, user.balance - cost)
        user.updated_at = datetime.utcnow()
        logger.info(f"余额扣除成功: 用户ID={user_id}, 旧余额={old_balance}, 费用={cost}, 新余额={user.balance}")
        return True
    except Exception as e:
        logger.error(f"扣除余额时出错: {str(e)}")
        db.rollback()
        return False

def get_model_and_provider(db: Session, model_name: str) -> Tuple[Optional[Model], Optional[Provider]]:
    """获取模型和对应的供应商"""
    model = db.query(Model).filter(
        Model.name == model_name,
        Model.is_active == True
    ).first()
    
    if not model:
        return None, None
    
    provider = db.query(Provider).filter(
        Provider.id == model.provider_id,
        Provider.is_active == True
    ).first()
    
    return model, provider

@router.post("/chat/completions")
async def chat_completions(
    request: ChatCompletionRequest,
    api_key: ApiKey = Depends(validate_api_key),
    db: Session = Depends(get_db)
):
    """聊天完成接口"""
    start_time = time.time()
    
    # 获取模型和供应商
    model, provider = get_model_and_provider(db, request.model)
    
    if not model or not provider:
        raise HTTPException(
            status_code=404,
            detail=f"Model '{request.model}' not found or not available"
        )
    
    # 检查用户余额（初始检查）
    user = db.query(User).filter(User.id == api_key.user_id).first()
    if not user:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )
    
    if user.balance <= 0:
        raise HTTPException(
            status_code=402,
            detail="Insufficient balance. Please recharge your account."
        )
    
    # 调用供应商 API - 智能处理 base_url
    base_url = provider.base_url.rstrip('/')
    if not base_url.endswith('/v1'):
        base_url = base_url + '/v1'
    
    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {provider.api_key}"
    }
    
    url = f"{base_url}/chat/completions"
    request_data = request.model_dump(exclude_none=True)
    
    if request.stream:
        prompt_tokens = 0
        completion_tokens = 0
        total_tokens = 0
        final_status_code = 200
        error_message = ""
        
        async def generate() -> AsyncGenerator[str, None]:
            nonlocal prompt_tokens, completion_tokens, total_tokens, final_status_code, error_message
            try:
                logger.info(f"开始流式请求: {request.model}, URL: {url}")
                # 增加超时时间到 10 分钟，并禁用代理缓冲
                async with httpx.AsyncClient(
                    timeout=600.0,
                    limits=httpx.Limits(max_keepalive_connections=10, max_connections=20),
                    follow_redirects=True
                ) as client:
                    async with client.stream(
                        "POST",
                        url,
                        headers=headers,
                        json=request_data
                    ) as response:
                        final_status_code = response.status_code
                        logger.info(f"上游响应状态码: {response.status_code}")
                        response.raise_for_status()
                        
                        # 直接透传 SSE 流，同时解析 usage
                        async for line in response.aiter_lines():
                            if line:
                                yield line + '\n\n'
                                
                                # 尝试解析 JSON 来获取 usage 信息
                                if line.startswith('data: '):
                                    data_str = line[6:]
                                    if data_str.strip() != '[DONE]':
                                        try:
                                            data = json.loads(data_str)
                                            if 'usage' in data and data['usage']:
                                                usage = data['usage']
                                                prompt_tokens = usage.get('prompt_tokens', 0)
                                                completion_tokens = usage.get('completion_tokens', 0)
                                                total_tokens = usage.get('total_tokens', 0)
                                        except json.JSONDecodeError:
                                            pass
            except httpx.HTTPStatusError as e:
                final_status_code = e.response.status_code if e.response else 500
                error_message = f"HTTP错误: {str(e)}"
                logger.error(f"流式请求HTTP错误: {error_message}")
                # 发生错误时，尝试发送错误信息
                try:
                    error_msg = f'data: {{"error": "{str(e)}"}}\n\n'
                    yield error_msg
                except:
                    pass
            except Exception as e:
                final_status_code = 500
                error_message = f"错误: {str(e)}"
                logger.error(f"流式请求错误: {error_message}")
                # 发生错误时，尝试发送错误信息
                try:
                    error_msg = f'data: {{"error": "{str(e)}"}}\n\n'
                    yield error_msg
                except:
                    pass
            finally:
                # 在新的数据库会话中处理费用扣除和记录
                try:
                    # 计算费用
                    cost = 0.0
                    if model:
                        # 检查是否是按次收费模型
                        if model.price_per_request and model.price_per_request > 0:
                            cost = model.price_per_request
                            logger.info(f"按次收费模型: price_per_request={model.price_per_request}, cost={cost}")
                        elif total_tokens > 0:
                            cost = (prompt_tokens * model.price_input / 1000000) + (completion_tokens * model.price_output / 1000000)
                            logger.info(f"按token收费模型: prompt_tokens={prompt_tokens}, completion_tokens={completion_tokens}, price_input={model.price_input}, price_output={model.price_output}, cost={cost}")
                    logger.info(f"最终费用: cost={cost}")
                    
                    # 创建新的数据库会话来处理最终操作
                    from database import SessionLocal
                    new_db = SessionLocal()
                    try:
                        # 记录请求日志
                        new_db.add(ApiRequest(
                            api_key_id=api_key.id,
                            user_id=api_key.user_id,
                            model=request.model,
                            endpoint="/v1/chat/completions",
                            request_method="POST",
                            request_body=json.dumps(request_data, ensure_ascii=False),
                            response_body=error_message[:1000] if error_message else "",
                            status_code=final_status_code,
                            prompt_tokens=prompt_tokens,
                            completion_tokens=completion_tokens,
                            total_tokens=total_tokens,
                            cost=cost,
                            execution_time=time.time() - start_time,
                            ip_address=None
                        ))
                        
                        # 更新配额使用
                        if total_tokens > 0:
                            api_key_obj = new_db.query(ApiKey).filter(ApiKey.id == api_key.id).first()
                            if api_key_obj:
                                api_key_obj.quota_used += total_tokens
                        
                        # 扣除用户余额
                        if cost > 0:
                            deduct_user_balance(new_db, api_key.user_id, cost)
                        
                        new_db.commit()
                        logger.info(f"流式请求完成, token: {total_tokens}, 状态: {final_status_code}")
                    except Exception as db_error:
                        logger.error(f"数据库操作失败: {str(db_error)}")
                        new_db.rollback()
                    finally:
                        new_db.close()
                except Exception as e:
                    logger.error(f"finally块处理失败: {str(e)}")
        
        return StreamingResponse(
            generate(),
            media_type="text/event-stream",
            headers={
                "Cache-Control": "no-cache, no-transform",
                "Connection": "keep-alive",
                "X-Accel-Buffering": "no",
                "Access-Control-Allow-Origin": "*",
                "Access-Control-Allow-Headers": "*"
            }
        )
    else:
        # 非流式响应
        try:
            logger.info(f"开始非流式请求: {request.model}, URL: {url}")
            # 增加超时时间到 5 分钟
            async with httpx.AsyncClient(timeout=300.0, follow_redirects=True) as client:
                response = await client.post(
                    url,
                    headers=headers,
                    json=request_data
                )
                response.raise_for_status()
                response_data = response.json()
        except httpx.HTTPError as e:
            logger.error(f"非流式请求错误: {str(e)}")
            # 记录错误日志
            try:
                db.add(ApiRequest(
                    api_key_id=api_key.id,
                    user_id=api_key.user_id,
                    model=request.model,
                    endpoint="/v1/chat/completions",
                    request_method="POST",
                    request_body=json.dumps(request_data, ensure_ascii=False),
                    response_body=str(e)[:1000],
                    status_code=502,
                    prompt_tokens=0,
                    completion_tokens=0,
                    total_tokens=0,
                    execution_time=time.time() - start_time,
                    ip_address=None
                ))
                db.commit()
            except:
                db.rollback()
            raise HTTPException(
                status_code=502,
                detail=f"Upstream service error: {str(e)}"
            )
        
        # 解析 token 使用量
        prompt_tokens = response_data.get("usage", {}).get("prompt_tokens", 0)
        completion_tokens = response_data.get("usage", {}).get("completion_tokens", 0)
        total_tokens = response_data.get("usage", {}).get("total_tokens", 0)
        
        # 计算费用
        cost = 0.0
        if model:
            # 检查是否是按次收费模型
            if model.price_per_request and model.price_per_request > 0:
                cost = model.price_per_request
                logger.info(f"按次收费模型: price_per_request={model.price_per_request}, cost={cost}")
            elif total_tokens > 0:
                cost = (prompt_tokens * model.price_input / 1000000) + (completion_tokens * model.price_output / 1000000)
                logger.info(f"按token收费模型: prompt_tokens={prompt_tokens}, completion_tokens={completion_tokens}, price_input={model.price_input}, price_output={model.price_output}, cost={cost}")
        logger.info(f"最终费用: cost={cost}")
        
        # 记录请求日志
        db.add(ApiRequest(
            api_key_id=api_key.id,
            user_id=api_key.user_id,
            model=request.model,
            endpoint="/v1/chat/completions",
            request_method="POST",
            request_body=json.dumps(request_data, ensure_ascii=False),
            response_body=json.dumps(response_data, ensure_ascii=False)[:2000],
            status_code=response.status_code,
            prompt_tokens=prompt_tokens,
            completion_tokens=completion_tokens,
            total_tokens=total_tokens,
            cost=cost,
            execution_time=time.time() - start_time,
            ip_address=None
        ))
        
        # 更新配额使用
        api_key.quota_used += total_tokens
        
        # 扣除用户余额
        if cost > 0:
            deduct_user_balance(db, api_key.user_id, cost)
        
        db.commit()
        
        logger.info(f"非流式请求完成, token: {total_tokens}, 状态: {response.status_code}")
        return response_data
