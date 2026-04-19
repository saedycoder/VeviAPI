from database import SessionLocal, Setting

db = SessionLocal()

print("=== 邮箱设置 ===")
settings = db.query(Setting).all()
for setting in settings:
    if setting.key.startswith('smtp') or setting.key.startswith('email'):
        print(f"{setting.key}: {setting.value}")

db.close()
