"""
蓝鹰AI网关 (BlueEagle AI Gateway) - 流式输出示例
支持所有模型的流式响应，实时逐字输出
官网: https://ahg.codes
"""

from openai import OpenAI

# ============ 配置 ============
client = OpenAI(
    base_url="https://ahg.codes/v1",
    api_key="YOUR_API_KEY",  # 替换为您的API Key
)

# ============ 流式调用示例 ============
def stream_chat(model: str, messages: list, title: str = ""):
    """通用流式调用函数"""
    if title:
        print(f"\n{'=' * 50}")
        print(f"🤖 {title}")
        print(f"   模型: {model}")
        print(f"{'=' * 50}")

    stream = client.chat.completions.create(
        model=model,
        messages=messages,
        stream=True,
    )

    full_response = ""
    for chunk in stream:
        if chunk.choices and chunk.choices[0].delta.content:
            content = chunk.choices[0].delta.content
            full_response += content
            print(content, end="", flush=True)

    print("\n")
    return full_response


# ============ 示例1: GPT-4o 流式对话 ============
response = stream_chat(
    model="gpt-4o",
    messages=[
        {"role": "system", "content": "你是一个创意写作助手。"},
        {"role": "user", "content": "写一首关于AI和人类协作的短诗。"},
    ],
    title="GPT-4o 流式输出",
)

# ============ 示例2: Claude 流式对话 ============
response = stream_chat(
    model="claude-sonnet-4-20250514",
    messages=[
        {"role": "user", "content": "Explain the concept of AI gateway in 3 sentences."},
    ],
    title="Claude 4 Sonnet 流式输出",
)

# ============ 示例3: Gemini 流式对话 ============
response = stream_chat(
    model="gemini-2.5-pro",
    messages=[
        {"role": "user", "content": "用中文介绍一下蓝鹰AI网关的优势。"},
    ],
    title="Gemini 2.5 Pro 流式输出",
)

print("✅ 所有流式示例执行完成！")
print("🌐 更多信息请访问: https://ahg.codes")
