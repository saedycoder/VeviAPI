#!/usr/bin/env python3
"""
查看和管理数据库用户
"""

from database import SessionLocal, User
from api.security import get_password_hash

def list_users():
    """列出所有用户"""
    db = SessionLocal()
    try:
        users = db.query(User).all()
        print(f"数据库中有 {len(users)} 个用户:\n")
        for user in users:
            print(f"  ID: {user.id}")
            print(f"  用户名: {user.username}")
            print(f"  邮箱: {user.email}")
            print(f"  管理员: {user.is_admin}")
            print(f"  激活: {user.is_active}")
            print(f"  余额: ¥{user.balance:.2f}")
            print("-" * 40)
    finally:
        db.close()

def reset_admin_password():
    """重置管理员密码为 admin123"""
    db = SessionLocal()
    try:
        admin = db.query(User).filter(User.username == "admin").first()
        if admin:
            admin.password_hash = get_password_hash("admin123")
            db.commit()
            print("管理员密码已重置为: admin123")
        else:
            print("未找到管理员用户")
    except Exception as e:
        print(f"重置密码失败: {e}")
        db.rollback()
    finally:
        db.close()

def create_test_user():
    """创建一个测试用户"""
    db = SessionLocal()
    try:
        # 检查用户是否已存在
        test_user = db.query(User).filter(User.username == "test").first()
        if test_user:
            print("测试用户已存在")
            return
        
        hashed_password = get_password_hash("test123")
        new_user = User(
            username="test",
            email="test@veviflow.com",
            password_hash=hashed_password,
            is_admin=False,
            is_active=True,
            balance=100.0
        )
        db.add(new_user)
        db.commit()
        db.refresh(new_user)
        print("测试用户创建成功！")
        print("用户名: test")
        print("密码: test123")
        print("邮箱: test@veviflow.com")
        print("余额: ¥100.00")
    except Exception as e:
        print(f"创建用户失败: {e}")
        db.rollback()
    finally:
        db.close()

if __name__ == "__main__":
    print("=" * 40)
    print("用户管理工具")
    print("=" * 40)
    print("\n1. 列出所有用户")
    print("2. 重置管理员密码")
    print("3. 创建测试用户")
    print("\n选择操作 (1-3): ", end="")
    
    choice = input().strip()
    
    if choice == "1":
        list_users()
    elif choice == "2":
        reset_admin_password()
    elif choice == "3":
        create_test_user()
    else:
        print("无效的选择")
