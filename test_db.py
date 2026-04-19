#!/usr/bin/env python3
"""
测试数据库连接和初始化
"""

import sys
import os

print("=" * 60)
print("VeviFlow 数据库测试")
print("=" * 60)

# 1. 测试SQLite
print("\n[1/5] 测试SQLite模块...")
try:
    import sqlite3
    print(f"✓ SQLite 可用，版本: {sqlite3.sqlite_version}")
except ImportError as e:
    print(f"✗ SQLite 模块导入失败: {e}")
    print("请安装SQLite开发库后重新编译Python")
    sys.exit(1)

# 2. 测试SQLAlchemy
print("\n[2/5] 测试SQLAlchemy...")
try:
    from sqlalchemy import create_engine
    print("✓ SQLAlchemy 可用")
except ImportError as e:
    print(f"✗ SQLAlchemy 导入失败: {e}")
    print("请运行: pip install sqlalchemy")
    sys.exit(1)

# 3. 检查目录权限
print("\n[3/5] 检查目录权限...")
current_dir = os.getcwd()
print(f"当前目录: {current_dir}")

if os.access(current_dir, os.W_OK):
    print("✓ 目录可写")
else:
    print("✗ 目录不可写，请检查权限")
    sys.exit(1)

# 4. 测试数据库创建
print("\n[4/5] 测试数据库创建...")
try:
    from database import init_db, SessionLocal, User
    from api.security import get_password_hash
    
    init_db()
    print("✓ 数据库表创建成功")
    
    # 5. 测试创建管理员
    print("\n[5/5] 测试创建管理员...")
    db = SessionLocal()
    try:
        admin = db.query(User).filter(User.username == "admin").first()
        if admin:
            print("管理员账户已存在，重置密码...")
            admin.password_hash = get_password_hash("admin123")
        else:
            print("创建新管理员账户...")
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
        print("✓ 管理员账户创建/更新成功")
    finally:
        db.close()
    
    print("\n" + "=" * 60)
    print("测试完成！所有检查通过")
    print("=" * 60)
    print("\n登录信息：")
    print("  用户名: admin")
    print("  密码:   admin123")
    print("\n现在可以登录系统了！")
    print("=" * 60)
    
except Exception as e:
    print(f"\n✗ 错误: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)
