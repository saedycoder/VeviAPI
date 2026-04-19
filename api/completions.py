from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
import time
import json
import requests
from typing import Optional, Tuple

from database import get_db, ApiKey, ApiRequest, Model, Provider, User
from api.schemas import CompletionRequest
from api.security import validate_api_key

router = APIRouter()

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

@router.post("/completions")
async def completions(
    request: CompletionRequest,
    api_key: ApiKey = Depends(validate_api_key),
    db: Session = Depends(get_db)
):
    """文本完成接口"""
    start_time = time.time()
    
    # 获取模型和供应商
    model, provider = get_model_and_provider(db, request.model)
    
    if not model or not provider:
        raise HTTPException(
            status_code=404,
            detail=f"Model '{request.model}' not found or not available"
        )
    
    # 检查用户余额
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
    
    url = f"{base_url}/completions"
    request_data = request.model_dump(exclude_none=True)
    
    try:
        response = requests.post(
            url,
            headers=headers,
            json=request_data,
            timeout=60
        )
        response.raise_for_status()
    except requests.exceptions.RequestException as e:
        raise HTTPException(
            status_code=502,
            detail=f"Upstream service error: {str(e)}"
        )
    
    execution_time = time.time() - start_time
    response_data = response.json()
    
    prompt_tokens = response_data.get("usage", {}).get("prompt_tokens", 0)
    completion_tokens = response_data.get("usage", {}).get("completion_tokens", 0)
    total_tokens = response_data.get("usage", {}).get("total_tokens", 0)
    
    # 计算费用
    cost = 0.0
    if total_tokens > 0 and model:
        cost = (prompt_tokens * model.price_input / 1000000) + (completion_tokens * model.price_output / 1000000)
    
    db.add(ApiRequest(
        api_key_id=api_key.id,
        user_id=api_key.user_id,
        endpoint="/v1/completions",
        request_method="POST",
        request_body=json.dumps(request_data, ensure_ascii=False),
        response_body=json.dumps(response_data, ensure_ascii=False),
        status_code=response.status_code,
        prompt_tokens=prompt_tokens,
        completion_tokens=completion_tokens,
        total_tokens=total_tokens,
        execution_time=execution_time,
        ip_address=None
    ))
    
    # 更新配额使用
    if total_tokens > 0:
        api_key.quota_used += total_tokens
    
    # 扣除用户余额
    if cost > 0:
        user.balance -= cost
        if user.balance < 0:
            user.balance = 0.0
    
    db.commit()
    
    return response_data
