#!/usr/bin/env python3
"""
快速初始化脚本 - 非交互式
直接创建数据库和管理员账户
"""

from database import init_db, SessionLocal, User
from api.security import get_password_hash

def main():
    print("=" * 50)
    print("VeviFlow 快速初始化")
    print("=" * 50)
    
    # 初始化数据库
    print("\n[1/3] 初始化数据库...")
    init_db()
    print("✓ 数据库初始化完成")
    
    # 创建管理员
    print("\n[2/3] 创建管理员账户...")
    db = SessionLocal()
    try:
        admin = db.query(User).filter(User.username == "admin").first()
        if admin:
            print("管理员账户已存在，正在重置密码...")
            admin.password_hash = get_password_hash("admin123")
            db.commit()
        else:
            hashed_password = get_password_hash("admin123")
            admin = User(
                username="admin",
                email="admin@veviflow.com",
                password_hash=hashed_password,
                is_admin=True,
                is_active=True,
                balance=1000.0
            )
            db.add(admin)
            db.commit()
            db.refresh(admin)
        print("✓ 管理员账户就绪")
    except Exception as e:
        print(f"✗ 错误: {e}")
        db.rollback()
        return
    finally:
        db.close()
    
    print("\n[3/3] 初始化完成！")
    print("=" * 50)
    print("\n登录信息：")
    print("  用户名: admin")
    print("  密码:   admin123")
    print("\n请妥善保管！")
    print("=" * 50)

if __name__ == "__main__":
    main()
