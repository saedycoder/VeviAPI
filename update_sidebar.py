import os

files_to_update = [
    'admin_users.html',
    'admin_keys.html',
    'admin_models.html',
    'admin_pricing.html',
    'admin_providers.html',
    'admin_usage.html',
    'admin_settings.html'
]

old_text = '''                <li>
                    <a href="/admin/providers" class="flex items-center p-3 text-gray-300 hover:bg-gray-700 rounded-lg">
                        <i class="fas fa-truck mr-3"></i>
                        供应商管理
                    </a>
                </li>
                <li>
                    <a href="/admin/usage" class="flex items-center p-3 text-gray-300 hover:bg-gray-700 rounded-lg">
                        <i class="fas fa-chart-bar mr-3"></i>
                        使用统计
                    </a>
                </li>'''

new_text = '''                <li>
                    <a href="/admin/providers" class="flex items-center p-3 text-gray-300 hover:bg-gray-700 rounded-lg">
                        <i class="fas fa-truck mr-3"></i>
                        供应商管理
                    </a>
                </li>
                <li>
                    <a href="/admin/redemption" class="flex items-center p-3 text-gray-300 hover:bg-gray-700 rounded-lg">
                        <i class="fas fa-ticket-alt mr-3"></i>
                        兑换码管理
                    </a>
                </li>
                <li>
                    <a href="/admin/usage" class="flex items-center p-3 text-gray-300 hover:bg-gray-700 rounded-lg">
                        <i class="fas fa-chart-bar mr-3"></i>
                        使用统计
                    </a>
                </li>'''

for filename in files_to_update:
    filepath = os.path.join('templates', filename)
    if os.path.exists(filepath):
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()
        
        if old_text in content:
            content = content.replace(old_text, old_text)
            with open(filepath, 'w', encoding='utf-8') as f:
                f.write(content)
            print(f'Updated: {filename}')
        else:
            print(f'Skipped (pattern not found): {filename}')
    else:
        print(f'File not found: {filename}')

print('Done!')
