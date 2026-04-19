from database import init_db, SessionLocal, Setting

def create_default_email_settings():
    db = SessionLocal()
    try:
        # 定义默认邮箱设置
        default_settings = [
            ("smtp_host", "", "SMTP服务器地址", "email"),
            ("smtp_port", "587", "SMTP端口", "email"),
            ("smtp_username", "", "SMTP用户名", "email"),
            ("smtp_password", "", "SMTP密码", "email"),
            ("smtp_from_email", "", "发件人邮箱", "email"),
            ("smtp_from_name", "VeviFlow", "发件人名称", "email"),
            ("smtp_use_tls", "true", "使用TLS加密", "email"),
            ("email_verification_enabled", "false", "邮箱绑定验证", "email"),
            ("email_register_enabled", "false", "注册邮箱验证", "email"),
            ("email_reset_password_enabled", "false", "密码重置功能", "email"),
        ]
        
        for key, value, description, category in default_settings:
            existing = db.query(Setting).filter(Setting.key == key).first()
            if not existing:
                setting = Setting(
                    key=key,
                    value=value,
                    description=description,
                    category=category
                )
                db.add(setting)
                print(f"添加设置: {key}")
        
        db.commit()
        print("\n默认邮箱设置创建完成！")
        print("请在管理后台的系统设置 -> 邮箱设置中配置您的SMTP信息")
        
    finally:
        db.close()

if __name__ == "__main__":
    print("初始化邮箱设置...")
    init_db()
    create_default_email_settings()
