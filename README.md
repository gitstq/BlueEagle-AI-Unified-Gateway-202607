<div align="center">

# 🦅 蓝鹰AI网关 | BlueEagle AI Gateway

### 全球顶尖大模型统一API网关 — 一站式接入所有主流AI模型

**One Gateway, All Models. 0.09x Cost, 100% Native.**

[![GitHub](https://img.shields.io/badge/GitHub-Repository-181717?logo=github)](https://github.com/BlueEagle-AI/BlueEagle-AI-Gateway)
[![0.09x](https://img.shields.io/badge/Cost-0.09x_Official-brightgreen)](https://ahg.codes)
[![1:1](https://img.shields.io/badge/Recharge-1%3A1_Rate-blue)](https://ahg.codes)
[![Native](https://img.shields.io/badge/Pool-100%25_Native_Accounts-orange)](https://ahg.codes)
[![OpenAI Compatible](https://img.shields.io/badge/API-OpenAI_Compatible-10a37f)](https://ahg.codes)
[![Free Trial](https://img.shields.io/badge/Trial-Free_Credits-purple)](https://ahg.codes)

**🔗 官方网站：[https://ahg.codes](https://ahg.codes)**

> **充1元 = 1美元官方额度，仅付9%的价格，享受100%原生AI模型**

</div>

---

## 📖 项目简介 / About

**蓝鹰AI网关**是一个面向全球开发者的高质量AI大模型中转服务。我们提供统一、稳定、极速的API网关，让您通过一个接口即可调用 OpenAI GPT、Anthropic Claude、Google Gemini 等全球顶尖大模型。

**BlueEagle AI Gateway** is a premium AI LLM gateway for developers worldwide. Access OpenAI GPT, Anthropic Claude, Google Gemini, and more through a single unified API endpoint.

### 为什么选择蓝鹰？/ Why BlueEagle?

| 特性 | 蓝鹰AI网关 | 其他中转站 |
|------|-----------|-----------|
| **充值比例** | **1:1**（充1元=1美元） | 通常 5:1 ~ 10:1 |
| **消耗倍率** | **0.09x**（仅9%价格） | 0.3x ~ 1x |
| **号池质量** | **100%原生官方** | 混合/共享/二手 |
| **故障切换** | 毫秒级自动切换 | 手动或无 |
| **免费测试** | ✅ 注册即送额度 | ❌ 多数无 |
| **API兼容** | OpenAI原生兼容 | 部分兼容 |

---

## ✨ 核心优势 / Core Advantages

### 💰 极致性价比 — 0.09x
仅付官方价格的 **9%**，同样的模型，同样的质量，不到十分之一的成本。按量计费，用多少付多少，**额度永久有效，不清零**。

### 💎 1:1 充值比例
充 **1元人民币 = 1美元官方额度**，无汇率损耗，无隐藏扣费，每一分钱都转化为实实在在的AI能力。

### 🔒 100% 原生官方号池
所有模型均从**原生官方账号池**直接调用，无掺假、无共享、无二次中转。响应速度、模型质量与官方完全一致。

### ⚡ 多账号智能负载均衡
内置多账号智能调度系统，毫秒级自动故障切换，确保服务**高可用、零中断**。

### 🔌 零代码迁移
完全兼容 OpenAI 接口规范，只需更换 `base_url`，**一行代码即可接入**，无需修改任何业务逻辑。

### 🎁 免费测试
注册即送测试额度，零成本体验所有模型，满意后再充值。

---

## 📋 支持模型 / Supported Models

| 提供商 | 模型 | 状态 |
|--------|------|------|
| **OpenAI** | GPT-4o, GPT-4o-mini, GPT-4-Turbo, GPT-3.5-Turbo, o1, o1-mini, o3-mini | ✅ 已支持 |
| **Anthropic** | Claude 4 Sonnet, Claude 4 Opus, Claude 3.5 Sonnet, Claude 3.5 Haiku, Claude 3 Opus | ✅ 已支持 |
| **Google** | Gemini 2.5 Pro, Gemini 2.5 Flash, Gemini 2.0 Flash, Gemini 1.5 Pro | ✅ 已支持 |
| **Antigravity** | Antigravity 全系列 | ✅ 已支持 |
| **DeepSeek** | DeepSeek V3, DeepSeek-R1 | 🔜 即将支持 |
| **通义千问** | Qwen-Max, Qwen-Plus | 🔜 即将支持 |
| **Meta** | Llama 3, Llama 3.1 | 🔜 即将支持 |

> 📌 持续更新中，更多模型敬请期待！模型名称与官方完全一致，直接使用即可。

---

## 🚀 快速开始 / Quick Start

### 方式一：curl

```bash
curl https://ahg.codes/v1/chat/completions \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer YOUR_API_KEY" \
  -d '{
    "model": "gpt-4o",
    "messages": [
      {"role": "user", "content": "Hello from BlueEagle AI Gateway!"}
    ]
  }'
```

### 方式二：Python（OpenAI SDK）

```python
from openai import OpenAI

# 只需更换 base_url 和 api_key，其他代码完全不变
client = OpenAI(
    base_url="https://ahg.codes/v1",
    api_key="YOUR_API_KEY"
)

response = client.chat.completions.create(
    model="gpt-4o",
    messages=[
        {"role": "user", "content": "Hello from BlueEagle AI Gateway!"}
    ]
)

print(response.choices[0].message.content)
```

### 方式三：Node.js

```javascript
import OpenAI from 'openai';

const client = new OpenAI({
  baseURL: 'https://ahg.codes/v1',
  apiKey: 'YOUR_API_KEY',
});

const response = await client.chat.completions.create({
  model: 'gpt-4o',
  messages: [
    { role: 'user', content: 'Hello from BlueEagle AI Gateway!' }
  ],
});

console.log(response.choices[0].message.content);
```

### 方式四：Claude 模型调用

```python
from openai import OpenAI

client = OpenAI(
    base_url="https://ahg.codes/v1",
    api_key="YOUR_API_KEY"
)

# 使用 Claude 模型，接口完全兼容
response = client.chat.completions.create(
    model="claude-sonnet-4-20250514",
    messages=[
        {"role": "user", "content": "Hello from Claude via BlueEagle!"}
    ]
)

print(response.choices[0].message.content)
```

### 方式五：流式输出（Streaming）

```python
from openai import OpenAI

client = OpenAI(
    base_url="https://ahg.codes/v1",
    api_key="YOUR_API_KEY"
)

stream = client.chat.completions.create(
    model="gpt-4o",
    messages=[{"role": "user", "content": "给我讲一个故事"}],
    stream=True
)

for chunk in stream:
    if chunk.choices[0].delta.content:
        print(chunk.choices[0].delta.content, end="")
```

> 💡 **提示**：所有调用方式仅需将 `base_url` 替换为 `https://ahg.codes/v1`，API Key 替换为蓝鹰的 Key，即可无缝迁移。

---

## 💰 充值与计费 / Pricing & Billing

### 计费说明

| 项目 | 说明 |
|------|------|
| **充值比例** | 1元人民币 = 1美元官方额度（1:1） |
| **实际消耗** | 仅为官方定价的 9%（0.09x倍率） |
| **计费方式** | 按量计费，用多少扣多少 |
| **额度有效期** | **永久有效，不清零** |
| **最低充值** | 低门槛，小额度也可充值 |

### 费用示例

以 **GPT-4o** 为例（官方定价 $5/1M input tokens）：

| 使用量 | 官方费用 | 蓝鹰费用 | 节省 |
|--------|---------|---------|------|
| 100万 tokens | $5.00 ≈ ¥36 | **$0.45 ≈ ¥1** | **节省97%** |
| 1000万 tokens | $50.00 ≈ ¥360 | **$4.50 ≈ ¥10** | **节省97%** |
| 1亿 tokens | $500.00 ≈ ¥3600 | **$45.00 ≈ ¥100** | **节省97%** |

> 🎯 实际使用中，充值1元即可获得约222万GPT-4o input tokens的使用量！

---

## ⚔️ 竞品对比 / Competition Comparison

| 对比维度 | 蓝鹰AI网关 | OpenRouter | OneAPI | 其他中转站 |
|---------|-----------|-----------|--------|-----------|
| **充值比例** | **1:1** | ~7:1 | ~8:1 | 5:1~10:1 |
| **消耗倍率** | **0.09x** | 1x | 1x | 0.3x~1x |
| **综合成本** | **极低 ⭐⭐⭐⭐⭐** | 高 | 高 | 中 |
| **号池质量** | **100%原生** | 混合 | 依赖配置 | 未知 |
| **负载均衡** | **智能多账号** | 基础 | 基础 | 无/手动 |
| **故障切换** | **毫秒级自动** | 无 | 无 | 无 |
| **免费测试** | ✅ | ✅ | ❌ | 少数 |
| **API兼容** | **OpenAI原生** | OpenAI | OpenAI | 部分 |
| **额度有效期** | **永久** | 30天 | 永久 | 不定 |

---

## 🛠️ 项目文件结构 / Project Structure

```
BlueEagle-AI-Gateway/
├── README.md                    # 本文档 - 项目说明（中英双语）
├── examples/
│   ├── python_example.py        # Python 完整调用示例
│   ├── nodejs_example.js         # Node.js 完整调用示例
│   ├── curl_example.sh           # cURL 完整调用示例
│   └── streaming_example.py     # 流式输出示例
└── LICENSE                      # MIT 开源许可证
```

---

## 📞 联系与支持 / Contact & Support

- 🌐 **官方网站**：[https://ahg.codes](https://ahg.codes)
- 📧 **邮箱**：通过官网联系
- 💬 **在线客服**：官网在线咨询
- 🔑 **获取API Key**：[立即注册](https://ahg.codes)

---

## ⭐ Star History

如果这个项目对你有帮助，请给一个 Star ⭐

If this project helps you, please give it a Star ⭐

---

## ⚠️ 免责声明 / Disclaimer

本仓库为蓝鹰AI网关的介绍与使用说明仓库。所有AI模型的版权归原作者所有。蓝鹰AI网关仅提供API中转服务，不存储用户对话内容，不干预模型输出结果。

This repository serves as documentation for the BlueEagle AI Gateway service. All AI models are copyrighted by their respective owners. BlueEagle AI Gateway only provides API relay services and does not store user conversation content or manipulate model outputs.

---

<div align="center">

**🦅 蓝鹰AI网关 — 让AI触手可及**

**[立即注册，免费体验](https://ahg.codes)**

Made with ❤️ by BlueEagle AI Team

</div>
