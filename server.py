import os
import json
import requests
from dotenv import load_dotenv

# 导入 FastAPI 相关的库
from fastapi import FastAPI
from pydantic import BaseModel

# 1. 初始化 FastAPI 应用
app = FastAPI(title="我的第一个 AI 接口")

# 加载 .env 密钥
load_dotenv()
api_key = os.getenv("DEEPSEEK_API_KEY")

url = "https://api.deepseek.com/chat/completions"
headers = {
    "Content-Type": "application/json",
    "Authorization": f"Bearer {api_key}"
}


# 2. 定义用户发过来的数据格式（使用 Pydantic）
# 这里规定：用户通过网页访问时，必须发来一个包含 "question" 字段的 JSON
class UserRequest(BaseModel):
    question: str
    tone: str = "暴躁"  # 确保这里加上了 tone 字段


@app.post("/ask")
def ask_ai(request: UserRequest):
    # 构造发给大模型的数据
    data = {
        "model": "deepseek-chat",
        "messages": [
            # 注意这行最后的引号和大括号，必须完整闭合
            {"role": "system", "content": f"你是一个语气非常{request.tone}的AI助手。"},
            {"role": "user", "content": request.question}
        ],
        "temperature": 0.7
    }

    # 发送请求给大模型
    response = requests.post(url, headers=headers, json=data)

    if response.status_code == 200:
        # 解析大模型的回答
        ai_reply = response.json()["choices"][0]["message"]["content"]
        # 将结果以 JSON 格式返回给网页
        return {
            "status": "success",
            "question": request.question,
            "answer": ai_reply
        }
    else:
        return {"status": "error", "message": f"大模型请求失败: {response.status_code}"}