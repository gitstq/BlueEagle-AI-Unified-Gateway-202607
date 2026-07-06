#!/bin/bash
# ============================================================
# 蓝鹰AI网关 (BlueEagle AI Gateway) - cURL 调用示例
# 官网: https://ahg.codes
# ============================================================

# ============ 配置 ============
API_KEY="YOUR_API_KEY"  # 替换为您的API Key，获取地址: https://ahg.codes
BASE_URL="https://ahg.codes/v1"

# ============================================================
# 示例1: 调用 GPT-4o
# ============================================================
echo "============================================"
echo "示例1: 调用 GPT-4o"
echo "============================================"

curl -s "${BASE_URL}/chat/completions" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer ${API_KEY}" \
  -d '{
    "model": "gpt-4o",
    "messages": [
      {"role": "system", "content": "你是一个专业的AI助手。"},
      {"role": "user", "content": "请用一句话介绍蓝鹰AI网关的核心优势。"}
    ],
    "max_tokens": 100,
    "temperature": 0.7
  }' | python3 -m json.tool 2>/dev/null || curl -s "${BASE_URL}/chat/completions" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer ${API_KEY}" \
  -d '{
    "model": "gpt-4o",
    "messages": [
      {"role": "system", "content": "你是一个专业的AI助手。"},
      {"role": "user", "content": "请用一句话介绍蓝鹰AI网关的核心优势。"}
    ],
    "max_tokens": 100,
    "temperature": 0.7
  }'

echo ""

# ============================================================
# 示例2: 调用 Claude 4 Sonnet
# ============================================================
echo "============================================"
echo "示例2: 调用 Claude 4 Sonnet"
echo "============================================"

curl -s "${BASE_URL}/chat/completions" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer ${API_KEY}" \
  -d '{
    "model": "claude-sonnet-4-20250514",
    "messages": [
      {"role": "user", "content": "What is the advantage of using an AI gateway?"}
    ]
  }' | python3 -m json.tool 2>/dev/null || curl -s "${BASE_URL}/chat/completions" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer ${API_KEY}" \
  -d '{
    "model": "claude-sonnet-4-20250514",
    "messages": [
      {"role": "user", "content": "What is the advantage of using an AI gateway?"}
    ]
  }'

echo ""

# ============================================================
# 示例3: 调用 Gemini 2.5 Pro
# ============================================================
echo "============================================"
echo "示例3: 调用 Gemini 2.5 Pro"
echo "============================================"

curl -s "${BASE_URL}/chat/completions" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer ${API_KEY}" \
  -d '{
    "model": "gemini-2.5-pro",
    "messages": [
      {"role": "user", "content": "Explain quantum computing in simple terms."}
    ]
  }' | python3 -m json.tool 2>/dev/null || curl -s "${BASE_URL}/chat/completions" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer ${API_KEY}" \
  -d '{
    "model": "gemini-2.5-pro",
    "messages": [
      {"role": "user", "content": "Explain quantum computing in simple terms."}
    ]
  }'

echo ""

# ============================================================
# 示例4: 查看可用模型列表
# ============================================================
echo "============================================"
echo "示例4: 查看可用模型列表"
echo "============================================"

curl -s "${BASE_URL}/models" \
  -H "Authorization: Bearer ${API_KEY}" | python3 -m json.tool 2>/dev/null || curl -s "${BASE_URL}/models" \
  -H "Authorization: Bearer ${API_KEY}"

echo ""
echo "✅ 示例执行完成！"
echo "🌐 更多信息请访问: https://ahg.codes"
