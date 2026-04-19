#!/usr/bin/env python3
"""
设置SMTP邮箱配置
"""

from database import init_db, SessionLocal, Setting

print("=" * 60)
print("设置SMTP邮箱配置")
print("=" * 60)

# 初始化数据库
init_db()
db = SessionLocal()

try:
    # SMTP配置 - 请根据您的邮箱修改这里！
    smtp_settings = {
        "smtp_host": "smtp.qq.com",           # SMTP服务器
        "smtp_port": "587",                    # SMTP端口
        "smtp_username": "your-email@qq.com", # 您的邮箱地址
        "smtp_password": "your-auth-code",     # 邮箱授权码（不是登录密码！）
        "smtp_from_email": "your-email@qq.com", # 发件人邮箱
        "smtp_from_name": "VeviFlow",          # 发件人名称
        "smtp_use_tls": "true"                 # 是否使用TLS
    }
    
    print("\n当前配置：")
    for key, value in smtp_settings.items():
        if key == "smtp_password":
            print(f"  {key}: ********")
        else:
            print(f"  {key}: {value}")
    
    print("\n正在保存配置...")
    
    # 保存或更新设置
    for key, value in smtp_settings.items():
        setting = db.query(Setting).filter(Setting.key == key, Setting.category == "email").first()
        if setting:
            setting.value = value
            print(f"  更新: {key}")
        else:
            setting = Setting(key=key, value=value, category="email")
            db.add(setting)
            print(f"  新增: {key}")
    
    db.commit()
    
    print("\n" + "=" * 60)
    print("✓ SMTP配置已保存！")
    print("=" * 60)
    print("\n注意：")
    print("1. 请修改 setup_smtp.py 中的配置为您的真实信息")
    print("2. QQ邮箱需要在 设置-账户 中开启SMTP并获取授权码")
    print("3. 163邮箱需要在 设置-POP3/SMTP/IMAP 中开启服务")
    print("4. 配置完成后，请重启Python项目")
    print("=" * 60)
    
finally:
    db.close()
