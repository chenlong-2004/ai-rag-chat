import os
import json
import requests
from dotenv import load_dotenv

# 1. 加载 .env 文件里的密钥
load_dotenv()
api_key = os.getenv("DEEPSEEK_API_KEY")

if not api_key:
    print("❌ 错误：没有在 .env 文件中找到 DEEPSEEK_API_KEY，请检查！")
    exit()

# 2. 设置请求基础信息
url = "https://api.deepseek.com/chat/completions"
headers = {
    "Content-Type": "application/json",
    "Authorization": f"Bearer {api_key}"
}

# 3. 第一次请求：测试基本对话
print("\n>>> 正在测试基础调用...")
data_basic = {
    "model": "deepseek-chat",
    "messages": [
        {"role": "system", "content": "你是一个严谨的 AI 助手。"},
        {"role": "user", "content": "用一句话解释什么是 RAG？"}
    ],
    "temperature": 0.5
}

response = requests.post(url, headers=headers, json=data_basic)
if response.status_code == 200:
    reply = response.json()["choices"][0]["message"]["content"]
    print(f"✅ 模型回复: {reply}")
else:
    print(f"❌ 请求失败，状态码：{response.status_code}")
    print(response.text)

# 4. 第二次请求：强制要求输出 JSON（AI 应用开发的核心技能）
print("\n>>> 正在测试 JSON 结构化输出...")
data_json = {
    "model": "deepseek-chat",
    "messages": [
        {"role": "system", "content": "你是一个JSON输出器，只输出合法的JSON，不要包含任何markdown标记（如```json）。"},
        {"role": "user",
         "content": "提取这句话里的技术名词和用途：'LangChain 是一个用于构建 LLM 应用的开发框架。' 输出格式要求：{'technology': '...', 'purpose': '...'}"}
    ],
    "temperature": 0.1  # 降低随机性
}

response_json = requests.post(url, headers=headers, json=data_json)
if response_json.status_code == 200:
    content = response_json.json()["choices"][0]["message"]["content"]
    print(f"✅ 模型原始输出:\n{content}")

    # 尝试解析这段 JSON
    try:
        parsed_data = json.loads(content)
        print("\n🎉 解析成功！提取的数据如下：")
        print(f"技术名词: {parsed_data['technology']}")
        print(f"用途: {parsed_data['purpose']}")
    except Exception as e:
        print(f"\n❌ 解析 JSON 失败，模型输出格式不对: {e}")
else:
    print(f"❌ 请求失败，状态码：{response_json.status_code}")