from database import engine, Base
import sqlite3

# 检查是否是SQLite数据库
DATABASE_URL = "sqlite:///./vevi_api.db"

if DATABASE_URL.startswith("sqlite"):
    # 对于SQLite，我们需要直接添加列
    conn = sqlite3.connect('vevi_api.db')
    cursor = conn.cursor()
    
    try:
        # 尝试添加cost列
        cursor.execute("ALTER TABLE api_requests ADD COLUMN cost REAL DEFAULT 0.0")
        print("成功添加 cost 列到 api_requests 表")
    except sqlite3.OperationalError as e:
        if "duplicate column name" in str(e):
            print("cost 列已存在，跳过")
        else:
            print(f"错误: {e}")
    
    conn.commit()
    conn.close()
else:
    # 对于其他数据库，使用Base.metadata.create_all
    # 这只会创建不存在的表
    Base.metadata.create_all(bind=engine)
    print("数据库结构已更新")
