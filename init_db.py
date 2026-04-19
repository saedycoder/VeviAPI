from database import init_db, SessionLocal, User
from api.security import get_password_hash

def create_default_admin():
    db = SessionLocal()
    try:
        # 检查是否已存在管理员
        admin = db.query(User).filter(User.username == "admin").first()
        if admin:
            print("管理员账户已存在")
            return
        
        # 创建默认管理员
        hashed_password = get_password_hash("admin123")
        admin = User(
            username="admin",
            email="admin@veviflow.com",
            password_hash=hashed_password,
            is_admin=True,
            is_active=True,
            balance=1000.0,
            notify_email=True,
            notify_billing=True,
            notify_announcement=False
        )
        db.add(admin)
        db.commit()
        db.refresh(admin)
        print(f"默认管理员创建成功！")
        print(f"用户名: admin")
        print(f"密码: admin123")
        print(f"邮箱: admin@veviflow.com")
    finally:
        db.close()

if __name__ == "__main__":
    print("初始化数据库...")
    init_db()
    print("数据库初始化完成")
    print("\n创建默认管理员...")
    create_default_admin()
