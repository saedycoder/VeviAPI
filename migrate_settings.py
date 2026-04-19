import sqlite3
from datetime import datetime

def migrate_settings():
    conn = sqlite3.connect('vevi_api.db')
    cursor = conn.cursor()
    
    # 检查是否已有 category 列
    cursor.execute("PRAGMA table_info(settings)")
    columns = [col[1] for col in cursor.fetchall()]
    
    if 'category' not in columns:
        print("Adding category column to settings...")
        cursor.execute("ALTER TABLE settings ADD COLUMN category TEXT DEFAULT 'general'")
    
    # 定义默认设置
    default_settings = [
        # 通用设置
        ('site_name', 'VeviFlow', 'general', '站点名称'),
        ('site_description', 'OpenAI API compatible platform', 'general', '站点描述'),
        ('allow_registration', 'true', 'general', '允许用户注册'),
        ('initial_balance', '0', 'general', '新用户初始余额'),
        
        # 性能设置
        ('max_requests_per_minute', '60', 'performance', '每分钟最大请求数'),
        ('request_timeout', '30', 'performance', '请求超时时间（秒）'),
        
        # 系统设置
        ('default_price_input', '0.001', 'system', '默认输入价格（每1K tokens）'),
        ('default_price_output', '0.002', 'system', '默认输出价格（每1K tokens）'),
        
        # 邮箱设置
        ('smtp_host', '', 'email', 'SMTP服务器地址'),
        ('smtp_port', '587', 'email', 'SMTP端口'),
        ('smtp_username', '', 'email', 'SMTP用户名'),
        ('smtp_password', '', 'email', 'SMTP密码'),
        ('smtp_from_email', '', 'email', '发件人邮箱'),
        ('smtp_from_name', 'VeviFlow', 'email', '发件人名称'),
        ('smtp_use_tls', 'true', 'email', '使用TLS加密'),
        ('email_verification_enabled', 'false', 'email', '启用邮箱验证'),
        ('email_register_enabled', 'false', 'email', '启用注册邮箱验证'),
        ('email_reset_password_enabled', 'false', 'email', '启用密码重置功能'),
    ]
    
    # 插入或更新默认设置
    for key, value, category, description in default_settings:
        cursor.execute("SELECT id FROM settings WHERE key = ?", (key,))
        existing = cursor.fetchone()
        
        if existing:
            cursor.execute("""
                UPDATE settings 
                SET value = ?, category = ?, description = ? 
                WHERE key = ?
            """, (value, category, description, key))
        else:
            cursor.execute("""
                INSERT INTO settings (key, value, category, description, created_at, updated_at)
                VALUES (?, ?, ?, ?, ?, ?)
            """, (key, value, category, description, datetime.utcnow().isoformat(), datetime.utcnow().isoformat()))
    
    conn.commit()
    conn.close()
    print("Settings migration completed!")

if __name__ == '__main__':
    migrate_settings()
