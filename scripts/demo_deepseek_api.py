"""演示：直接用 HTTP 调用 DeepSeek（原 main.py 迁移）。

运行方式（项目根目录）：python -m scripts.demo_deepseek_api
"""
import json

from app.core.llm import chat_completion
from app.core.prompts import JSON_EXTRACTOR_SYSTEM, build_json_extract_user_message

print("\n>>> 正在测试基础调用...")
reply = chat_completion(
    [
        {"role": "system", "content": "你是一个严谨的 AI 助手。"},
        {"role": "user", "content": "用一句话解释什么是 RAG？"},
    ],
    temperature=0.5,
)
print(f"✅ 模型回复: {reply}")

print("\n>>> 正在测试 JSON 结构化输出...")
content = chat_completion(
    [
        {"role": "system", "content": JSON_EXTRACTOR_SYSTEM},
        {"role": "user", "content": build_json_extract_user_message("LangChain 是一个用于构建 LLM 应用的开发框架。")},
    ],
    temperature=0.1,
)
print(f"✅ 模型原始输出:\n{content}")

try:
    parsed_data = json.loads(content)
    print("\n🎉 解析成功！提取的数据如下：")
    print(f"技术名词: {parsed_data['technology']}")
    print(f"用途: {parsed_data['purpose']}")
except Exception as e:
    print(f"\n❌ 解析 JSON 失败，模型输出格式不对: {e}")
