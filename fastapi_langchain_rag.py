import os
from dotenv import load_dotenv
from fastapi import FastAPI
from pydantic import BaseModel

# LangChain 组件
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_text_splitters import RecursiveCharacterTextSplitter

# 1. 初始化 FastAPI
app = FastAPI(title="基于 LangChain 的企业智能客服")

# 2. 初始化 LangChain 的模型和流水线
load_dotenv()
api_key = os.getenv("DEEPSEEK_API_KEY")
llm = ChatOpenAI(api_key=api_key, base_url="https://api.deepseek.com", model="deepseek-chat", temperature=0.1)

long_text = """
公司的年假规定：员工入职满一年后，每年享有 5 天带薪年假。满三年后，每年享有 10 天。
公司的报销规定：单次出差餐费补贴上限为 100 元，住宿费上限为 400 元，需保留发票。
公司的打卡规定：每天上午 9 点前打卡，迟到超过 3 次扣除当月全勤奖。
"""
# 切分文档
text_splitter = RecursiveCharacterTextSplitter(chunk_size=40, chunk_overlap=10, separators=["\n"])
docs = text_splitter.create_documents([long_text])

# 构建 Prompt 和 Chain
prompt = ChatPromptTemplate.from_messages([
    ("system",
     "你是一个企业智能客服。请严格根据我提供的【参考资料】来回答用户的问题。如果参考资料中没有相关信息，请直接回答“抱歉，资料库中没有相关规定”，绝对不要自己编造。"),
    ("user", "【参考资料】：{context}\n\n【用户问题】：{question}")
])
chain = prompt | llm | StrOutputParser()


# 3. 定义接口输入格式
class UserQuery(BaseModel):
    question: str


# 4. 定义 API 接口
@app.post("/ask_rag_langchain")
def ask_rag(request: UserQuery):
    query = request.question

    # 第一步：极简检索（找资料）
    context = ""
    for doc in docs:
        # 如果问题里的字在文档片段里出现，就把它当做参考资料
        if any(word in doc.page_content for word in query):
            context += doc.page_content + "\n"

    # 第二步：如果没搜到资料，直接返回兜底话术
    if not context:
        return {"answer": "抱歉，资料库中没有相关规定。"}

    # 第三步：调用 LangChain 流水线生成回答
    result = chain.invoke({
        "context": context,
        "question": query
    })

    return {
        "status": "success",
        "retrieved_context": context.strip(),
        "answer": result
    }