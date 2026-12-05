import os
import requests
from dotenv import load_dotenv
from fastapi import FastAPI
from pydantic import BaseModel

# 1. 初始化 FastAPI 和 大模型配置
app = FastAPI(title="企业智能客服 RAG 接口")
load_dotenv()
api_key = os.getenv("DEEPSEEK_API_KEY")
url = "https://api.deepseek.com/chat/completions"
headers = {
    "Content-Type": "application/json",
    "Authorization": f"Bearer {api_key}"
}

# 2. 准备本地资料库
documents = [
    "公司的年假规定：员工入职满一年后，每年享有 5 天带薪年假。满三年后，每年享有 10 天。",
    "公司的报销规定：单次出差餐费补贴上限为 100 元，住宿费上限为 400 元，需保留发票。",
    "公司的打卡规定：每天上午 9 点前打卡，迟到超过 3 次扣除当月全勤奖。",
    "公司的设备规定：程序员入职标配 MacBook Pro 16 寸，显示器可选 27 寸 4K。"
]


# 3. 极简检索函数（咱们昨天验证过的纯 Python 版）
def retrieve_context(query, docs):
    best_doc = ""
    max_score = 0
    for doc in docs:
        score = 0
        for char in query:
            if char in doc:
                score += 1
        if score > max_score:
            max_score = score
            best_doc = doc
    return best_doc


# 4. 定义前端传数据的格式
class RagRequest(BaseModel):
    question: str


# 5. 定义带 RAG 逻辑的接口
@app.post("/ask_rag")
def ask_rag(request: RagRequest):
    user_question = request.question

    # 第一步：去资料库检索
    context = retrieve_context(user_question, documents)

    # 第二步：拼接 Prompt，发给大模型
    data = {
        "model": "deepseek-chat",
        "messages": [
            {
                "role": "system",
                "content": "你是一个企业智能客服。请严格根据我提供的【参考资料】来回答用户的问题。如果参考资料中没有相关信息，请直接回答“抱歉，公司的资料库中没有相关规定”，绝对不要自己编造。"
            },
            {
                "role": "user",
                "content": f"【参考资料】：{context}\n\n【用户问题】：{user_question}"
            }
        ],
        "temperature": 0.1
    }

    response = requests.post(url, headers=headers, json=data)

    if response.status_code == 200:
        answer = response.json()["choices"][0]["message"]["content"]
        return {
            "status": "success",
            "retrieved_context": context,  # 把检索到的原文也返回，方便调试
            "answer": answer
        }
    else:
        return {"status": "error", "message": f"大模型请求失败: {response.status_code}"}