#!/usr/bin/env python3
"""重置数据库"""

from database import init_db, SessionLocal, User, Setting
from api.security import get_password_hash
from datetime import datetime

def main():
    print("VeviFlow 数据库重置")
    print("="*50)
    
    print("\n[1/4] 初始化数据库表...")
    init_db()
    print("数据库表创建成功")
    
    db = SessionLocal()
    try:
        print("\n[2/4] 创建默认管理员账户...")
        
        # 检查是否已存在admin
        existing_admin = db.query(User).filter(User.username == "admin").first()
        if existing_admin:
            print("管理员已存在，删除重建")
            db.delete(existing_admin)
            db.commit()
        
        # 创建新admin
        admin = User(
            username="admin",
            email="admin@veviflow.com",
            password_hash=get_password_hash("admin123"),
            is_active=True,
            is_admin=True,
            balance=1000.0
        )
        db.add(admin)
        db.commit()
        db.refresh(admin)
        print("管理员创建成功")
        
        print("\n[3/4] 添加默认设置...")
        
        default_settings = [
            {"key": "site_name", "value": "VeviFlow", "category": "general"},
            {"key": "site_description", "value": "专业的AI聚合平台", "category": "general"},
            {"key": "site_logo", "value": "/static/images/favicon.png", "category": "general"},
            {"key": "epay_url", "value": "https://zpayz.cn/", "category": "epay"},
            {"key": "epay_pid", "value": "", "category": "epay"},
            {"key": "epay_key", "value": "", "category": "epay"},
            {"key": "epay_notify_url", "value": "", "category": "epay"},
            {"key": "epay_return_url", "value": "", "category": "epay"},
            {"key": "analytics_enabled", "value": "false", "category": "analytics"},
        ]
        
        for setting_data in default_settings:
            setting = db.query(Setting).filter(Setting.key == setting_data["key"]).first()
            if setting:
                setting.value = setting_data["value"]
            else:
                setting = Setting(
                    key=setting_data["key"],
                    value=setting_data["value"],
                    category=setting_data["category"]
                )
                db.add(setting)
        
        db.commit()
        print("默认设置添加成功")
        
        print("\n[4/4] 完成！")
        print("="*50)
        print("\n登录信息:")
        print("  用户名: admin")
        print("  密码:   admin123")
        print("="*50)
        
    except Exception as e:
        print(f"错误: {e}")
        import traceback
        traceback.print_exc()
        db.rollback()
    finally:
        db.close()

if __name__ == "__main__":
    main()
