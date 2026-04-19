from sqlalchemy import create_engine, text
import os
from dotenv import load_dotenv

load_dotenv()
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./vevi_api.db")

engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False} if DATABASE_URL.startswith("sqlite") else {})

def migrate_database():
    print("开始数据库迁移...")
    
    try:
        with engine.begin() as conn:
            # 检查是否是 SQLite
            if DATABASE_URL.startswith("sqlite"):
                # SQLite 需要特殊处理 - 重建表
                print("检测到 SQLite 数据库，执行重建...")
                
                # 读取当前表结构
                result = conn.execute(text("PRAGMA table_info(api_requests)"))
                columns = [row[1] for row in result.fetchall()]
                
                if 'model' not in columns:
                    print("添加 model 列到 api_requests 表...")
                    
                    # SQLite 的 ALTER TABLE 支持有限，我们需要重建表
                    # 1. 重命名旧表
                    conn.execute(text("ALTER TABLE api_requests RENAME TO api_requests_old"))
                    
                    # 2. 创建新表
                    conn.execute(text("""
                        CREATE TABLE api_requests (
                            id INTEGER PRIMARY KEY,
                            api_key_id INTEGER NOT NULL,
                            user_id INTEGER NOT NULL,
                            model VARCHAR(255),
                            endpoint VARCHAR(255) NOT NULL,
                            request_method VARCHAR(10) NOT NULL,
                            request_body TEXT,
                            response_body TEXT,
                            status_code INTEGER NOT NULL,
                            prompt_tokens INTEGER DEFAULT 0,
                            completion_tokens INTEGER DEFAULT 0,
                            total_tokens INTEGER DEFAULT 0,
                            execution_time FLOAT DEFAULT 0.0,
                            ip_address VARCHAR(50),
                            created_at DATETIME,
                            FOREIGN KEY(api_key_id) REFERENCES api_keys (id),
                            FOREIGN KEY(user_id) REFERENCES users (id)
                        )
                    """))
                    
                    # 3. 复制数据
                    conn.execute(text("""
                        INSERT INTO api_requests 
                        (id, api_key_id, user_id, endpoint, request_method, request_body, 
                         response_body, status_code, prompt_tokens, completion_tokens, 
                         total_tokens, execution_time, ip_address, created_at)
                        SELECT id, api_key_id, user_id, endpoint, request_method, request_body,
                               response_body, status_code, prompt_tokens, completion_tokens,
                               total_tokens, execution_time, ip_address, created_at
                        FROM api_requests_old
                    """))
                    
                    # 4. 删除旧表
                    conn.execute(text("DROP TABLE api_requests_old"))
                    
                    print("数据库迁移完成！")
                else:
                    print("model 列已存在，跳过迁移。")
            else:
                # 其他数据库（PostgreSQL, MySQL 等）
                print(f"检测到非 SQLite 数据库: {DATABASE_URL}")
                try:
                    conn.execute(text("ALTER TABLE api_requests ADD COLUMN model VARCHAR(255)"))
                    print("数据库迁移完成！")
                except Exception as e:
                    if "already exists" in str(e).lower():
                        print("model 列已存在，跳过迁移。")
                    else:
                        raise e
                        
    except Exception as e:
        print(f"迁移失败: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    migrate_database()
