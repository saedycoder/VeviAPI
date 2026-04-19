# VeviFlow平台使用文档

## 前言

VeviFlow为专业人士所用，非专业人士请绕道离开，啊，不是，呵呵，要是绕道离开，这篇文档的意义是什么呢？

废话不讲，此聚合平台基于OpenAI API通用接口开发，可一键对接200+全球大语言模型。类型包括但不限于：语言模型、绘画模型、音乐生成模型等。

此文档存在的意义便是，教导普通人也能顺利使用此API接口。现在介绍作者本人，作者研究AI行业已有七年之久，2018年家里公司第一个AI客服系本人打造。

（VeviFlow平台内有本作者亲自打造的一个大语言模型，叫做veviai:latest，可别小瞧他，虽然开发只有3B大小，但是性能却能实打实的越阶678B的大模型，且价格只需要0.5人民币/百万token，欢迎各位尝试）

好了好了，正式开始了。

---

# 一、普通用户使用指南

## （一）注册、登录

### 1. 访问官网

打开电脑浏览器，直接搜 VeviFlow 维域智创，就能进到官方首页。

页面右上角/侧边栏顶部，能看到注册/登录按钮，一眼就能找到。

### 2. 注册流程（新手一看就会）

点注册，填3个简单信息：

- **用户名**：字母+数字就行，别太长，注册后不能改；
- **邮箱**：QQ邮箱、163邮箱都可以，必须能收邮件；
- **密码**：大小写+数字+符号，长度≥8位，别用生日、手机号。

收验证码：

系统会发邮件到你填的邮箱，点开邮件里的链接，就算验证成功。

勾上用户协议，点完成注册，直接跳转到登录页。

### 3. 登录操作

输入邮箱/用户名 + 密码，点登录就能进平台；

忘记密码？点忘记密码，用邮箱收验证码就能重置；

小白建议：别在公共Wi-Fi登录，账号更安全。

### 4. 注册登录小提醒

- 信息必须真实，不然账号可能被封；
- 收不到验证码？把官方邮箱3486773945@qq.com加入白名单；
- 遇到问题刷新页面重来，别重复提交。

## （二）控制台

### 1. 控制台有什么

控制台就是你用平台的总控制面板，所有功能都在这，小白也能轻松看懂：

**顶部数据面板（一眼看明白）**

- 当前余额：还剩多少钱，点充值就能加钱；
- 今日请求：今天用了多少次API；
- 本月请求：这个月用了多少次API；
- 今日Token消耗：今天用了多少token；
- 本月Token消耗：这个月用了多少token；
- 累计Token消耗：一共用了多少token。

**左侧功能栏（最常用的都在这）**

- 控制台：总览页面；
- API密钥：调用AI的钥匙，必须要有；
- 模型广场：浏览所有可用模型；
- 文档：就是你现在看的这个；
- 聊天：在线聊天界面；
- 使用统计：看你用AI的所有记录；
- 余额充值：充钱的地方；
- 账户设置：改密码、绑邮箱等。

简单说：控制台=看余额+管钥匙+查记录+充钱。

### 2. 如何申请API密钥

API密钥 = 调用AI的钥匙，没有它用不了任何模型！

全程3步搞定，超简单：

1. 登录平台，左侧点API密钥 → 点创建密钥；
2. 简单填信息：
   - 名称：随便写，比如"我的AI钥匙"；
   - 其他选项：小白全部默认不用改；
3. 点创建，系统会生成一串sk-开头的密钥。

⚠️ **重要**：这个密钥只显示一次，立刻复制保存好，关掉页面就再也看不到了！

### 3. 余额充值

充值就是你在平台的零钱袋，充钱、领奖励、花钱都在这。

#### （1）账户充值

- 进入余额充值，选支付方式（微信/支付宝）；
- 选固定金额档位，不用自己算；
- 跳转到微信/支付宝付款；
- 付完回平台刷新，余额立刻到账。

#### （2）兑换码充值

- 找到兑换码充值；
- 把兑换码原样输入（别错、别加空格）；
- 点确认兑换，余额直接增加。

#### （3）充值小白常识

- 余额用来支付AI使用费用，花多少扣多少；
- 所有消费、充值记录都能在账单里查到；
- 只在平台内充值，别点陌生链接。

### 4. 账户设置

账户设置 = 管账号安全 + 改界面习惯，不懂的功能别动！

#### （1）修改密码

- 点修改密码；
- 输入旧密码 → 新密码 → 确认新密码；
- 保存即可，密码别太简单。

#### （2）删除账户

⚠️ **千万别乱点！**

删除后，余额、记录全部清空，永远找不回来。

## （三）模型广场

### 1. 模型广场怎么用

模型广场就是逛超市，货架上全是AI模型，看上哪个就用哪个。

每个模型卡片上都写清楚：

- 模型名称：叫什么；
- 模型描述：能做什么；
- 输入价格：每百万token多少钱；
- 输出价格：每百万token多少钱；
- 有些模型是按次收费的，每次调用固定费用。

### 2. 推荐模型

- **veviai:latest**：作者亲自打造，3B参数越阶678B，价格0.5元/百万token，性价比之王！
- 其他模型：根据你的需求选，贵有贵的道理，便宜也有好货。

## （四）聊天页面

### 1. 怎么聊天

点左侧的"聊天"菜单，直接进入聊天界面。

这个界面是内嵌的在线聊天工具，不用配置任何东西，直接选模型就能开始聊。

---

# 二、开发者使用指南

## （一）API基础信息

### 1. 接口地址

```
Base URL: https://your-domain.com/v1
```

本地开发时使用：

```
Base URL: http://127.0.0.1:8000/v1
```

### 2. 认证方式

所有API请求都需要在HTTP Header中携带API密钥：

```http
Authorization: Bearer sk-xxxxxxxxxxxxxxxxxxxxxxxx
Content-Type: application/json
```

## （二）获取模型列表

### 接口

```http
GET /v1/models
```

### 请求示例

```bash
curl https://your-domain.com/v1/models \
  -H "Authorization: Bearer sk-xxxxxxxxxxxxxxxxxxxxxxxx"
```

### 响应示例

```json
{
  "object": "list",
  "data": [
    {
      "id": "gpt-4",
      "object": "model",
      "created": 1699000000,
      "owned_by": "openai"
    },
    {
      "id": "veviai:latest",
      "object": "model",
      "created": 1699000000,
      "owned_by": "vevi"
    }
  ]
}
```

## （三）聊天完成（Chat Completions）

### 接口

```http
POST /v1/chat/completions
```

### 请求参数

| 参数 | 类型 | 必填 | 说明 |
|------|------|------|------|
| model | string | 是 | 模型ID，如 "gpt-4"、"veviai:latest" |
| messages | array | 是 | 消息数组 |
| temperature | number | 否 | 温度参数，默认1.0 |
| max_tokens | integer | 否 | 最大生成token数 |
| stream | boolean | 否 | 是否流式响应，默认false |

### 请求示例

```bash
curl https://your-domain.com/v1/chat/completions \
  -H "Authorization: Bearer sk-xxxxxxxxxxxxxxxxxxxxxxxx" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "veviai:latest",
    "messages": [
      {
        "role": "system",
        "content": "你是一个乐于助人的AI助手。"
      },
      {
        "role": "user",
        "content": "你好，请介绍一下自己。"
      }
    ],
    "temperature": 0.7
  }'
```

### 响应示例（非流式）

```json
{
  "id": "chatcmpl-123",
  "object": "chat.completion",
  "created": 1699000000,
  "model": "veviai:latest",
  "choices": [
    {
      "index": 0,
      "message": {
        "role": "assistant",
        "content": "你好！我是VeviAI，一个由VeviFlow团队开发的AI助手。我可以帮你回答问题、写代码、创作内容等。有什么我可以帮助你的吗？"
      },
      "finish_reason": "stop"
    }
  ],
  "usage": {
    "prompt_tokens": 30,
    "completion_tokens": 50,
    "total_tokens": 80
  }
}
```

### 流式响应示例

设置 `stream: true` 启用流式响应：

```bash
curl https://your-domain.com/v1/chat/completions \
  -H "Authorization: Bearer sk-xxxxxxxxxxxxxxxxxxxxxxxx" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "veviai:latest",
    "messages": [{"role": "user", "content": "你好"}],
    "stream": true
  }'
```

流式响应使用SSE（Server-Sent Events）格式，逐块返回数据。

## （四）文本完成（Completions）

### 接口

```http
POST /v1/completions
```

### 请求示例

```bash
curl https://your-domain.com/v1/completions \
  -H "Authorization: Bearer sk-xxxxxxxxxxxxxxxxxxxxxxxx" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "text-davinci-003",
    "prompt": "写一首关于春天的诗：",
    "max_tokens": 100,
    "temperature": 0.8
  }'
```

## （五）嵌入（Embeddings）

### 接口

```http
POST /v1/embeddings
```

### 请求示例

```bash
curl https://your-domain.com/v1/embeddings \
  -H "Authorization: Bearer sk-xxxxxxxxxxxxxxxxxxxxxxxx" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "text-embedding-ada-002",
    "input": "这是一段需要嵌入的文本"
  }'
```

## （六）使用SDK

### Python (OpenAI SDK)

```python
from openai import OpenAI

client = OpenAI(
    api_key="sk-xxxxxxxxxxxxxxxxxxxxxxxx",
    base_url="https://your-domain.com/v1"
)

# 聊天
response = client.chat.completions.create(
    model="veviai:latest",
    messages=[
        {"role": "user", "content": "你好"}
    ]
)
print(response.choices[0].message.content)

# 流式聊天
stream = client.chat.completions.create(
    model="veviai:latest",
    messages=[{"role": "user", "content": "你好"}],
    stream=True
)
for chunk in stream:
    if chunk.choices[0].delta.content:
        print(chunk.choices[0].delta.content, end="")
```

### JavaScript (OpenAI SDK)

```javascript
import OpenAI from 'openai';

const client = new OpenAI({
  apiKey: 'sk-xxxxxxxxxxxxxxxxxxxxxxxx',
  baseURL: 'https://your-domain.com/v1',
  dangerouslyAllowBrowser: true
});

// 聊天
async function chat() {
  const response = await client.chat.completions.create({
    model: 'veviai:latest',
    messages: [{ role: 'user', content: '你好' }]
  });
  console.log(response.choices[0].message.content);
}

// 流式聊天
async function streamChat() {
  const stream = await client.chat.completions.create({
    model: 'veviai:latest',
    messages: [{ role: 'user', content: '你好' }],
    stream: true
  });
  for await (const chunk of stream) {
    if (chunk.choices[0]?.delta?.content) {
      process.stdout.write(chunk.choices[0].delta.content);
    }
  }
}
```

## （七）错误处理

### 常见错误码

| HTTP状态码 | 说明 |
|-----------|------|
| 400 | 请求参数错误 |
| 401 | API密钥无效或未提供 |
| 402 | 余额不足 |
| 404 | 模型不存在或接口不存在 |
| 429 | 请求频率超限 |
| 500 | 服务器内部错误 |

### 错误响应格式

```json
{
  "error": {
    "message": "详细错误信息",
    "type": "error_type",
    "code": "error_code"
  }
}
```

## （八）最佳实践

### 1. 密钥安全

- 不要将API密钥提交到代码仓库
- 使用环境变量存储密钥
- 定期轮换密钥
- 如果密钥泄露，立即在平台删除并创建新密钥

### 2. 成本控制

- 先使用小模型测试
- 合理设置max_tokens
- 监控使用统计
- 设置余额提醒（手动检查）

### 3. 性能优化

- 使用流式响应提升用户体验
- 合理使用temperature参数
- 复用对话上下文

### 4. 错误重试

```python
import time
from openai import OpenAI, APIError, RateLimitError

client = OpenAI(api_key="sk-xxx", base_url="https://your-domain.com/v1")

def make_request_with_retry(messages, max_retries=3):
    for i in range(max_retries):
        try:
            return client.chat.completions.create(
                model="veviai:latest",
                messages=messages
            )
        except RateLimitError:
            wait_time = (i + 1) * 2
            print(f"触发限流，等待 {wait_time} 秒...")
            time.sleep(wait_time)
        except APIError as e:
            if i == max_retries - 1:
                raise e
            print(f"API错误，重试 {i+1}/{max_retries}")
    raise Exception("重试次数耗尽")
```

---

## 结语

好了，文档写到这里就差不多了。小白按照第一部分一步步来，肯定没问题；开发者看第二部分，接口完全兼容OpenAI，直接把base_url和api_key改一下就能用。

有问题？别着急，先看文档，文档里找不到答案再找客服。

客服QQ：3486773945  
微信：Liu_QHQ  
售后群：[点击进群](https://qm.qq.com/q/AicvVOXopE)

祝大家使用愉快！记得试试 veviai:latest，真的很好用！
