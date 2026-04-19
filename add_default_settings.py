from database import get_db, Setting
from sqlalchemy.orm import Session

def add_default_settings():
    db = next(get_db())
    
    default_settings = [
        {'key': 'site_name', 'value': 'VeviFlow'},
        {'key': 'site_description', 'value': '高效的AI API服务平台'},
        {'key': 'site_logo', 'value': ''},
        {'key': 'initial_balance', 'value': '0.0'}
    ]
    
    for setting_data in default_settings:
        existing = db.query(Setting).filter(Setting.key == setting_data['key']).first()
        if not existing:
            setting = Setting(key=setting_data['key'], value=setting_data['value'])
            db.add(setting)
            print(f'添加设置: {setting_data["key"]} = {setting_data["value"]}')
        else:
            print(f'设置已存在: {setting_data["key"]}')
    
    db.commit()
    print('默认设置添加完成!')

if __name__ == '__main__':
    add_default_settings()
