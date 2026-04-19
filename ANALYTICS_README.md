# VeviAPI 使用统计 - 合法、透明、隐私保护

## ✅ 特性

- ✅ 完全匿名 - 只发送匿名数据
- ✅ 用户完全控制 - 可随时开关
- ✅ 透明 - 代码完全开源
- ✅ 不收集隐私数据 - 不跟踪IP
- ✅ GDPR 合规

---

## 📊 收集的数据（完全匿名）

```json
{
  "anonymous_id": "随机UUID",
  "event_type": "事件类型",
  "timestamp": "时间戳",
  "platform": "VeviAPI",
  "version": "3.0.0"
}
```

---

## ❌ 不收集的

- IP 地址
- 用户信息
- API 密钥
- 数据库内容
- 任何隐私数据

---

## 🔧 如何使用

### 部署统计服务器

1. 将 `analytics_server/index.php` 上传到您的服务器
2. 确保 `data/` 目录可写
3. 访问即可

### 在系统中启用

1. 进入管理后台 → 系统设置
2. 找到"使用统计"开关
3. 用户可以自由选择开启或关闭

---

## 📄 文件说明

- `analytics_server/index.php` - 统计服务器
- `api/analytics.py` - 统计 API
- `COPYRIGHT_NOTICE.md` - 版权声明（AI 保护指令）
