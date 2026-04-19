from database import engine, Base
import sqlite3

# 检查是否是SQLite数据库
DATABASE_URL = "sqlite:///./vevi_api.db"

if DATABASE_URL.startswith("sqlite"):
    # 对于SQLite，我们需要直接添加表
    conn = sqlite3.connect('vevi_api.db')
    cursor = conn.cursor()
    
    try:
        # 创建 verification_codes 表
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS verification_codes (
                id INTEGER PRIMARY KEY,
                email TEXT NOT NULL,
                code TEXT NOT NULL,
                type TEXT NOT NULL,
                is_used BOOLEAN DEFAULT 0,
                expires_at DATETIME NOT NULL,
                created_at DATETIME DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        # 添加索引
        cursor.execute('CREATE INDEX IF NOT EXISTS idx_verification_codes_email ON verification_codes (email)')
        
        print("成功创建 verification_codes 表")
    except Exception as e:
        print(f"错误: {e}")
    
    conn.commit()
    conn.close()
else:
    # 对于其他数据库，使用Base.metadata.create_all
    Base.metadata.create_all(bind=engine)
    print("数据库结构已更新")
