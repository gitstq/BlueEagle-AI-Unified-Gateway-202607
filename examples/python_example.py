"""
蓝鹰AI网关 (BlueEagle AI Gateway) - Python 调用示例
支持 OpenAI GPT / Anthropic Claude / Google Gemini 等全系列模型
官网: https://ahg.codes
"""

from openai import OpenAI

# ============ 配置 ============
# 将 base_url 替换为蓝鹰AI网关地址，api_key 替换为您的API Key
# 获取API Key请访问: https://ahg.codes
client = OpenAI(
    base_url="https://ahg.codes/v1",
    api_key="YOUR_API_KEY",  # 替换为您的API Key
)

# ============ 示例1: 基础调用 GPT-4o ============
print("=" * 50)
print("示例1: 调用 GPT-4o")
print("=" * 50)

response = client.chat.completions.create(
    model="gpt-4o",
    messages=[
        {"role": "system", "content": "你是一个专业的AI助手。"},
        {"role": "user", "content": "请用一句话介绍蓝鹰AI网关的核心优势。"},
    ],
    max_tokens=100,
    temperature=0.7,
)

print(f"模型: {response.model}")
print(f"回答: {response.choices[0].message.content}")
print(f"消耗tokens: {response.usage.total_tokens}")


# ============ 示例2: 调用 Claude ============
print("\n" + "=" * 50)
print("示例2: 调用 Claude 4 Sonnet")
print("=" * 50)

response = client.chat.completions.create(
    model="claude-sonnet-4-20250514",
    messages=[
        {"role": "user", "content": "What is the advantage of using an AI gateway?"},
    ],
)

print(f"模型: {response.model}")
print(f"回答: {response.choices[0].message.content}")


# ============ 示例3: 调用 Gemini ============
print("\n" + "=" * 50)
print("示例3: 调用 Gemini 2.5 Pro")
print("=" * 50)

response = client.chat.completions.create(
    model="gemini-2.5-pro",
    messages=[
        {"role": "user", "content": "Explain quantum computing in simple terms."},
    ],
)

print(f"模型: {response.model}")
print(f"回答: {response.choices[0].message.content}")


# ============ 示例4: 多轮对话 ============
print("\n" + "=" * 50)
print("示例4: 多轮对话")
print("=" * 50)

messages = [
    {"role": "system", "content": "你是一个Python编程专家。"},
    {"role": "user", "content": "帮我写一个快速排序函数。"},
]

response = client.chat.completions.create(
    model="gpt-4o",
    messages=messages,
)

print(f"回答: {response.choices[0].message.content}")

# 继续对话
messages.append({"role": "assistant", "content": response.choices[0].message.content})
messages.append({"role": "user", "content": "能加上详细的注释吗？"})

response = client.chat.completions.create(
    model="gpt-4o",
    messages=messages,
)

print(f"\n追问回答: {response.choices[0].message.content}")


print("\n✅ 所有示例执行完成！")
print("🌐 更多信息请访问: https://ahg.codes")
