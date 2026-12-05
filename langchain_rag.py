import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
# 引入 LangChain 的超强文本分割器
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.documents import Document

# 1. 初始化模型
load_dotenv()
api_key = os.getenv("DEEPSEEK_API_KEY")
llm = ChatOpenAI(
    api_key=api_key,
    base_url="https://api.deepseek.com",
    model="deepseek-chat",
    temperature=0.1
)

# 2. 准备长文档（假设这是我们公司的一本员工手册）
long_text = """
公司的年假规定：员工入职满一年后，每年享有 5 天带薪年假。满三年后，每年享有 10 天。
公司的报销规定：单次出差餐费补贴上限为 100 元，住宿费上限为 400 元，需保留发票。
公司的打卡规定：每天上午 9 点前打卡，迟到超过 3 次扣除当月全勤奖。
公司的设备规定：程序员入职标配 MacBook Pro 16 寸，显示器可选 27 寸 4K。
"""

# 3. 【核心1】用 LangChain 的标准姿势进行切分（Chunking）
text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=40,      # 每块最大字符数
    chunk_overlap=10,   # 重叠字符数
    separators=["\n"]   # 优先按照换行符切，防止把一句话切断
)
# 把长文本切成 Document 对象列表
docs = text_splitter.create_documents([long_text])

print(f"✅ 成功切分为 {len(docs)} 个碎片！")

# 4. 【核心2】极简检索（为了不触发系统报错，我们在这里用简单的关键词匹配代替向量检索）
query = "出差去外地住宿能报销多少钱？"
context = ""
for doc in docs:
    # 简单粗暴地找包含“报销”和“住宿”的片段
    if "报销" in doc.page_content or "住宿" in doc.page_content:
        context += doc.page_content + "\n"

# 5. 【核心3】构建 RAG 的 Prompt 模板
prompt = ChatPromptTemplate.from_messages([
    ("system", "你是一个企业智能客服。请严格根据我提供的【参考资料】来回答用户的问题。如果参考资料中没有相关信息，请直接回答“抱歉，资料库中没有相关规定”，绝对不要自己编造。"),
    ("user", "【参考资料】：{context}\n\n【用户问题】：{question}")
])

# 6. 拼装流水线（Prompt -> LLM -> 输出解析器）
chain = prompt | llm | StrOutputParser()

# 7. 发起请求
print(f"\n👨‍💻 员工提问：{query}")
print(f"📚 检索到的参考资料：\n{context.strip()}")
print("\n>>> 正在让大模型基于资料回答...")

result = chain.invoke({
    "context": context,
    "question": query
})

print(f"\n🤖 AI 客服回答：\n{result}")