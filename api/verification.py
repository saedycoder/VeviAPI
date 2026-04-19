from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from datetime import datetime, timedelta
import random
import string

from database import get_db, User, VerificationCode, Setting
from services.email_service import send_email
from api.security import get_current_user
from api.schemas import SendCodeRequest, VerifyCodeRequest, ResetPasswordRequest

router = APIRouter()

def generate_verification_code(length=6):
    """生成验证码"""
    return ''.join(random.choices(string.digits, k=length))

def get_settings(db: Session):
    """获取邮箱设置"""
    settings = {}
    db_settings = db.query(Setting).all()
    for s in db_settings:
        settings[s.key] = s.value
    return settings

def is_email_enabled(db: Session):
    """检查邮箱功能是否启用"""
    settings = get_settings(db)
    return settings.get('smtp_host') and settings.get('smtp_port')

@router.post("/send-code")
async def send_verification_code(
    data: SendCodeRequest,
    db: Session = Depends(get_db)
):
    """发送验证码"""
    if not is_email_enabled(db):
        raise HTTPException(status_code=400, detail="邮箱功能未启用，请联系管理员")
    
    email = data.email
    type = data.type
    
    # 检查是否已有未过期的验证码
    existing_code = db.query(VerificationCode).filter(
        VerificationCode.email == email,
        VerificationCode.type == type,
        VerificationCode.is_used == False,
        VerificationCode.expires_at > datetime.utcnow()
    ).first()
    
    if existing_code:
        # 如果存在未过期的验证码，检查是否可以重新发送（至少等待60秒）
        time_since_created = datetime.utcnow() - existing_code.created_at
        if time_since_created.total_seconds() < 60:
            raise HTTPException(status_code=429, detail="请等待60秒后再试")
    
    # 生成新验证码
    code = generate_verification_code()
    expires_at = datetime.utcnow() + timedelta(minutes=10)
    
    # 删除旧的验证码
    db.query(VerificationCode).filter(
        VerificationCode.email == email,
        VerificationCode.type == type
    ).delete()
    
    # 保存新验证码
    verification_code = VerificationCode(
        email=email,
        code=code,
        type=type,
        expires_at=expires_at
    )
    db.add(verification_code)
    db.commit()
    
    # 发送邮件
    settings = get_settings(db)
    subject = "验证码"
    if type == "register":
        subject = "注册验证码"
    elif type == "login":
        subject = "登录验证码"
    elif type == "reset_password":
        subject = "密码重置验证码"
    elif type == "verify_email":
        subject = "邮箱验证验证码"
    
    body = f"""
    您的验证码是：{code}
    
    验证码将在10分钟后过期。
    
    如果这不是您本人的操作，请忽略此邮件。
    """
    
    try:
        send_email(
            to_email=email,
            subject=subject,
            body=body,
            settings=settings
        )
        return {"success": True, "message": "验证码已发送"}
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=500, detail=f"发送邮件失败: {str(e)}")

@router.post("/verify-code")
async def verify_code(
    data: VerifyCodeRequest,
    db: Session = Depends(get_db)
):
    """验证验证码"""
    verification_code = db.query(VerificationCode).filter(
        VerificationCode.email == data.email,
        VerificationCode.code == data.code,
        VerificationCode.type == data.type,
        VerificationCode.is_used == False,
        VerificationCode.expires_at > datetime.utcnow()
    ).first()
    
    if not verification_code:
        raise HTTPException(status_code=400, detail="验证码无效或已过期")
    
    # 标记为已使用
    verification_code.is_used = True
    db.commit()
    
    return {"success": True, "message": "验证成功"}

@router.post("/reset-password")
async def reset_password(
    data: ResetPasswordRequest,
    db: Session = Depends(get_db)
):
    """重置密码"""
    from api.security import get_password_hash
    
    # 验证验证码
    verification_code = db.query(VerificationCode).filter(
        VerificationCode.email == data.email,
        VerificationCode.code == data.code,
        VerificationCode.type == "reset_password",
        VerificationCode.is_used == False,
        VerificationCode.expires_at > datetime.utcnow()
    ).first()
    
    if not verification_code:
        raise HTTPException(status_code=400, detail="验证码无效或已过期")
    
    # 查找用户
    user = db.query(User).filter(User.email == data.email).first()
    if not user:
        raise HTTPException(status_code=404, detail="用户不存在")
    
    # 更新密码
    if len(data.new_password) < 6:
        raise HTTPException(status_code=400, detail="密码至少需要6位")
    
    user.password_hash = get_password_hash(data.new_password)
    verification_code.is_used = True
    db.commit()
    
    return {"success": True, "message": "密码重置成功"}
