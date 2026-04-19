from database import SessionLocal, User, ApiRequest

# 检查数据库中的用户和请求数据
db = SessionLocal()

print("=== 用户数据 ===")
users = db.query(User).all()
for user in users:
    print(f"用户ID: {user.id}, 用户名: {user.username}, 余额: {user.balance}")

print("\n=== 最近的API请求 ===")
requests = db.query(ApiRequest).order_by(ApiRequest.created_at.desc()).limit(10).all()
for req in requests:
    print(f"请求ID: {req.id}, 用户ID: {req.user_id}, 模型: {req.model}, Token: {req.total_tokens}, 状态码: {req.status_code}")

db.close()
