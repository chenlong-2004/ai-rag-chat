import os
import requests
from dotenv import load_dotenv

# 1. 加载配置
load_dotenv()
api_key = os.getenv("DEEPSEEK_API_KEY")
url = "https://api.deepseek.com/chat/completions"
headers = {
    "Content-Type": "application/json",
    "Authorization": f"Bearer {api_key}"
}

# 2. 模拟“本地知识库”文档
documents = [
    "公司的年假规定：员工入职满一年后，每年享有 5 天带薪年假。满三年后，每年享有 10 天。",
    "公司的报销规定：单次出差餐费补贴上限为 100 元，住宿费上限为 400 元，需保留发票。",
    "公司的打卡规定：每天上午 9 点前打卡，迟到超过 3 次扣除当月全勤奖。",
    "公司的设备规定：程序员入职标配 MacBook Pro 16 寸，显示器可选 27 寸 4K。"
]


# 3. 纯 Python 版的“极简检索器”
# （它的原理是：计算你的问题里，有多少个字/词命中了文档里的内容，命中越多的越相关）
def retrieve_context(query, docs):
    best_doc = ""
    max_score = 0
    for doc in docs:
        score = 0
        # 把问题拆成单字去匹配（简单粗暴，但绝对有效）
        for char in query:
            if char in doc:
                score += 1
        if score > max_score:
            max_score = score
            best_doc = doc
    return best_doc


# 4. RAG 核心流程
def ask_rag(question):
    print(f"\n👨‍💻 员工提问：{question}")

    # 步骤一：检索（纯 Python 实现）
    context = retrieve_context(question, documents)
    print(f"📚 检索到的参考资料：{context}")

    # 步骤二：生成（发给大模型）
    data = {
        "model": "deepseek-chat",
        "messages": [
            {
                "role": "system",
                "content": "你是一个企业智能客服。请严格根据我提供的【参考资料】来回答用户的问题。如果参考资料中没有相关信息，请直接回答“抱歉，公司的资料库中没有相关规定”，绝对不要自己编造。"
            },
            {
                "role": "user",
                "content": f"【参考资料】：{context}\n\n【用户问题】：{question}"
            }
        ],
        "temperature": 0.1
    }

    response = requests.post(url, headers=headers, json=data)
    if response.status_code == 200:
        answer = response.json()["choices"][0]["message"]["content"]
        print(f"🤖 AI 客服回答：{answer}\n")
    else:
        print(f"❌ 请求失败：{response.status_code}")


# 测试
ask_rag("我出差去上海，住宿最多能报销多少钱？")
ask_rag("咱们公司的老板是谁？")