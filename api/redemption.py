from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime
import random
import string

from database import get_db, RedemptionCode, RedemptionLog, User
from api.security import get_current_user
from api.admin import is_admin

router = APIRouter()

class RedemptionCodeCreate(BaseModel):
    type: str = "single"
    amount: float
    max_uses: int = 1
    expires_at: Optional[datetime] = None
    custom_code: Optional[str] = None

class RedemptionCodeResponse(BaseModel):
    id: int
    code: str
    type: str
    amount: float
    max_uses: int
    used_count: int
    is_active: bool
    expires_at: Optional[datetime]
    created_at: datetime
    
    class Config:
        from_attributes = True

def generate_code(length: int = 12) -> str:
    """生成兑换码"""
    chars = string.ascii_uppercase + string.digits
    return ''.join(random.choice(chars) for _ in range(length))

@router.get("/redemption-codes", response_model=List[RedemptionCodeResponse])
async def get_redemption_codes(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """获取所有兑换码（仅管理员）"""
    is_admin(current_user)
    
    codes = db.query(RedemptionCode).order_by(RedemptionCode.created_at.desc()).all()
    return codes

@router.post("/redemption-codes")
async def create_redemption_code(
    data: RedemptionCodeCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """创建兑换码（仅管理员）"""
    is_admin(current_user)
    
    code = None
    if data.type == "group" and data.custom_code:
        code = data.custom_code.strip().upper()
        existing = db.query(RedemptionCode).filter(RedemptionCode.code == code).first()
        if existing:
            raise HTTPException(status_code=400, detail="该兑换码已存在，请使用其他兑换码")
    else:
        code = generate_code()
    
    redemption_code = RedemptionCode(
        code=code,
        type=data.type,
        amount=data.amount,
        max_uses=data.max_uses if data.type == "group" else 1,
        expires_at=data.expires_at,
        created_by=current_user.id
    )
    
    db.add(redemption_code)
    db.commit()
    db.refresh(redemption_code)
    
    return {
        "message": "兑换码创建成功",
        "code": redemption_code
    }

@router.delete("/redemption-codes/{code_id}")
async def delete_redemption_code(
    code_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """删除兑换码（仅管理员）"""
    is_admin(current_user)
    
    redemption_code = db.query(RedemptionCode).filter(RedemptionCode.id == code_id).first()
    if not redemption_code:
        raise HTTPException(status_code=404, detail="兑换码不存在")
    
    db.delete(redemption_code)
    db.commit()
    
    return {"message": "兑换码删除成功"}

@router.put("/redemption-codes/{code_id}/toggle")
async def toggle_redemption_code(
    code_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """启用/禁用兑换码（仅管理员）"""
    is_admin(current_user)
    
    redemption_code = db.query(RedemptionCode).filter(RedemptionCode.id == code_id).first()
    if not redemption_code:
        raise HTTPException(status_code=404, detail="兑换码不存在")
    
    redemption_code.is_active = not redemption_code.is_active
    db.commit()
    
    return {
        "message": "兑换码状态更新成功",
        "is_active": redemption_code.is_active
    }

@router.post("/redeem")
async def redeem_code(
    code: str,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """用户使用兑换码"""
    redemption_code = db.query(RedemptionCode).filter(
        RedemptionCode.code == code.upper()
    ).first()
    
    if not redemption_code:
        raise HTTPException(status_code=404, detail="兑换码不存在")
    
    if not redemption_code.is_active:
        raise HTTPException(status_code=400, detail="兑换码已禁用")
    
    if redemption_code.expires_at and redemption_code.expires_at < datetime.utcnow():
        raise HTTPException(status_code=400, detail="兑换码已过期")
    
    if redemption_code.used_count >= redemption_code.max_uses:
        raise HTTPException(status_code=400, detail="兑换码已使用完毕")
    
    existing_log = db.query(RedemptionLog).filter(
        RedemptionLog.code_id == redemption_code.id,
        RedemptionLog.user_id == current_user.id
    ).first()
    
    if existing_log and redemption_code.type == "single":
        raise HTTPException(status_code=400, detail="您已使用过此兑换码")
    
    try:
        redemption_code.used_count += 1
        current_user.balance += redemption_code.amount
        
        log = RedemptionLog(
            code_id=redemption_code.id,
            user_id=current_user.id,
            amount=redemption_code.amount
        )
        db.add(log)
        
        db.commit()
        
        return {
            "message": "兑换成功",
            "amount": redemption_code.amount,
            "new_balance": current_user.balance
        }
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=500, detail="兑换失败")
