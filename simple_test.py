#!/usr/bin/env python3
"""
最简单的测试脚本 - 逐步排查
"""

print("=" * 60)
print("简单测试 - 逐步排查")
print("=" * 60)

# 1. 测试基本导入
print("\n[1] 测试基本导入...")
try:
    import sys
    print(f"✓ Python版本: {sys.version}")
except Exception as e:
    print(f"✗ 失败: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)

# 2. 测试passlib
print("\n[2] 测试passlib...")
try:
    from passlib.context import CryptContext
    print("✓ passlib导入成功")
    
    # 测试pbkdf2_sha256
    print("  测试pbkdf2_sha256...")
    pwd_context = CryptContext(schemes=["pbkdf2_sha256"], deprecated="auto")
    test_hash = pwd_context.hash("test123")
    print(f"  ✓ 哈希成功: {test_hash[:50]}...")
    
    # 测试验证
    ok = pwd_context.verify("test123", test_hash)
    print(f"  ✓ 验证成功: {ok}")
    
except Exception as e:
    print(f"✗ 失败: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)

# 3. 测试database模块
print("\n[3] 测试database模块...")
try:
    from database import init_db, SessionLocal, User
    print("✓ database导入成功")
except Exception as e:
    print(f"✗ 失败: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)

# 4. 测试初始化数据库
print("\n[4] 测试初始化数据库...")
try:
    init_db()
    print("✓ 数据库初始化成功")
except Exception as e:
    print(f"✗ 失败: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)

# 5. 测试创建用户
print("\n[5] 测试创建用户...")
try:
    from api.security import get_password_hash
    
    db = SessionLocal()
    try:
        # 检查admin是否存在
        admin = db.query(User).filter(User.username == "admin").first()
        if admin:
            print("  admin已存在，删除后重建...")
            db.delete(admin)
            db.commit()
        
        # 创建新admin
        print("  创建新admin...")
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
        print("✓ admin创建成功")
        print(f"  ID: {admin.id}")
        print(f"  用户名: {admin.username}")
        print(f"  邮箱: {admin.email}")
        
    finally:
        db.close()
        
except Exception as e:
    print(f"✗ 失败: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)

print("\n" + "=" * 60)
print("所有测试通过！")
print("=" * 60)
print("\n登录信息：")
print("  用户名: admin")
print("  密码:   admin123")
print("=" * 60)
