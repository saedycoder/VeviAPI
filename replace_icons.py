import os
import re

# 定义要替换的模式
patterns = [
    # 用户端页面模式: <i class="fas fa-robot text-blue-600 text-2xl mr-2"></i>
    (r'<i class="fas fa-robot text-blue-600 text-2xl mr-2"></i>',
     r'<img src="/static/images/favicon.png" alt="Logo" class="w-8 h-8 object-contain mr-2">'),
    
    # 管理后台页面模式: <i class="fas fa-robot text-blue-400 text-2xl mr-2"></i>
    (r'<i class="fas fa-robot text-blue-400 text-2xl mr-2"></i>',
     r'<img src="/static/images/favicon.png" alt="Logo" class="w-8 h-8 object-contain mr-2">'),
]

# 模板目录
templates_dir = r'd:\VeviFlow\v3\templates'

# 不需要修改的文件（已经手动修改过的）
exclude_files = [
    'dashboard.html',
    'login.html',
    'register.html',
    'admin_settings.html'  # 这个文件中有预览用的robot图标，保留它
]

# 遍历所有HTML文件
for filename in os.listdir(templates_dir):
    if filename.endswith('.html') and filename not in exclude_files:
        filepath = os.path.join(templates_dir, filename)
        print(f'Processing: {filename}')
        
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()
        
        original_content = content
        
        # 应用所有替换模式
        for pattern, replacement in patterns:
            content = re.sub(pattern, replacement, content)
        
        # 如果内容有变化，写回文件
        if content != original_content:
            with open(filepath, 'w', encoding='utf-8') as f:
                f.write(content)
            print(f'  ✓ Updated: {filename}')
        else:
            print(f'  - No changes: {filename}')

print('\nDone!')
