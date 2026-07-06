/**
 * 蓝鹰AI网关 (BlueEagle AI Gateway) - Node.js 调用示例
 * 支持 OpenAI GPT / Anthropic Claude / Google Gemini 等全系列模型
 * 官网: https://ahg.codes
 */

import OpenAI from 'openai';

// ============ 配置 ============
// 将 baseURL 替换为蓝鹰AI网关地址，apiKey 替换为您的API Key
// 获取API Key请访问: https://ahg.codes
const client = new OpenAI({
  baseURL: 'https://ahg.codes/v1',
  apiKey: 'YOUR_API_KEY', // 替换为您的API Key
});

// ============ 示例1: 基础调用 GPT-4o ============
async function example1_gpt4o() {
  console.log('='.repeat(50));
  console.log('示例1: 调用 GPT-4o');
  console.log('='.repeat(50));

  const response = await client.chat.completions.create({
    model: 'gpt-4o',
    messages: [
      { role: 'system', content: '你是一个专业的AI助手。' },
      { role: 'user', content: '请用一句话介绍蓝鹰AI网关的核心优势。' },
    ],
    max_tokens: 100,
    temperature: 0.7,
  });

  console.log(`模型: ${response.model}`);
  console.log(`回答: ${response.choices[0].message.content}`);
  console.log(`消耗tokens: ${response.usage.total_tokens}`);
}

// ============ 示例2: 调用 Claude ============
async function example2_claude() {
  console.log('\n' + '='.repeat(50));
  console.log('示例2: 调用 Claude 4 Sonnet');
  console.log('='.repeat(50));

  const response = await client.chat.completions.create({
    model: 'claude-sonnet-4-20250514',
    messages: [
      { role: 'user', content: 'What is the advantage of using an AI gateway?' },
    ],
  });

  console.log(`模型: ${response.model}`);
  console.log(`回答: ${response.choices[0].message.content}`);
}

// ============ 示例3: 调用 Gemini ============
async function example3_gemini() {
  console.log('\n' + '='.repeat(50));
  console.log('示例3: 调用 Gemini 2.5 Pro');
  console.log('='.repeat(50));

  const response = await client.chat.completions.create({
    model: 'gemini-2.5-pro',
    messages: [
      { role: 'user', content: 'Explain quantum computing in simple terms.' },
    ],
  });

  console.log(`模型: ${response.model}`);
  console.log(`回答: ${response.choices[0].message.content}`);
}

// ============ 示例4: 流式输出 ============
async function example4_streaming() {
  console.log('\n' + '='.repeat(50));
  console.log('示例4: 流式输出');
  console.log('='.repeat(50));

  const stream = await client.chat.completions.create({
    model: 'gpt-4o',
    messages: [
      { role: 'user', content: '给我讲一个关于AI的短故事。' },
    ],
    stream: true,
  });

  process.stdout.write('回答: ');
  for await (const chunk of stream) {
    const content = chunk.choices[0]?.delta?.content;
    if (content) {
      process.stdout.write(content);
    }
  }
  console.log();
}

// ============ 执行所有示例 ============
async function main() {
  try {
    await example1_gpt4o();
    await example2_claude();
    await example3_gemini();
    await example4_streaming();
    console.log('\n✅ 所有示例执行完成！');
    console.log('🌐 更多信息请访问: https://ahg.codes');
  } catch (error) {
    console.error('❌ 错误:', error.message);
    console.log('请检查:');
    console.log('  1. API Key 是否正确');
    console.log('  2. 网络连接是否正常');
    console.log('  获取API Key请访问: https://ahg.codes');
  }
}

main();
