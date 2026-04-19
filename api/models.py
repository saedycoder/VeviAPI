from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List

from database import get_db
from api.security import get_current_user
from database import Model, Provider, User

router = APIRouter()

def get_models_data(db: Session):
    """获取模型数据的公共函数"""
    models = db.query(Model).filter(Model.is_active == True).all()
    
    result = []
    for model in models:
        provider = db.query(Provider).filter(Provider.id == model.provider_id).first()
        
        # 生成模型描述
        description = ""
        model_type = model.type or "chat"
        
        if "gpt" in model.name.lower():
            description = "OpenAI GPT系列模型，适合各种对话和文本生成任务"
        elif "claude" in model.name.lower():
            description = "Anthropic Claude系列模型，擅长长文本处理"
        elif "qwen" in model.name.lower() or "wenxin" in model.name.lower():
            description = "国产大语言模型，支持中文优化"
        elif "dall-e" in model.name.lower() or "image" in model.name.lower():
            description = "图像生成模型，支持文生图和图生图"
        elif "tts" in model.name.lower() or "audio" in model.name.lower():
            description = "音频处理模型，支持语音合成和识别"
        elif "embedding" in model.name.lower():
            description = "向量嵌入模型，用于文本向量化"
        else:
            description = f"{model_type.capitalize()}类型模型，支持多种AI任务"
        
        result.append({
            "id": model.id,
            "name": model.name,
            "display_name": model.display_name or model.name,
            "type": model_type,
            "provider_id": model.provider_id,
            "provider_name": provider.name if provider else "Unknown",
            "price_input": model.price_input,
            "price_output": model.price_output,
            "price_per_request": model.price_per_request,
            "description": description,
            "created_at": model.created_at.isoformat() if model.created_at else None
        })
    
    return result

@router.get("/models")
async def get_available_models(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """获取所有可用的模型（仅显示激活的模型）- 需要登录"""
    return get_models_data(db)

@router.get("/models-public")
async def get_public_models(
    db: Session = Depends(get_db)
):
    """获取所有可用的模型（仅显示激活的模型）- 不需要登录"""
    return get_models_data(db)
