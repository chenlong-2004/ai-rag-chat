"""演示：用 LangChain LCEL 链调用 DeepSeek 并解析 JSON（原 langchain_demo.py 迁移）。

运行方式（项目根目录）：python -m scripts.demo_langchain
"""
from langchain_core.output_parsers import JsonOutputParser
from langchain_core.prompts import ChatPromptTemplate

from app.core.llm import get_llm
from app.core.prompts import JSON_EXTRACTOR_SYSTEM

prompt = ChatPromptTemplate.from_messages([
    ("system", JSON_EXTRACTOR_SYSTEM),
    ("user", "提取这句话里的技术名词和用途：'{text}'。输出格式要求：{{'technology': '...', 'purpose': '...'}}"),
])

chain = prompt | get_llm() | JsonOutputParser()

print(">>> 正在通过 LangChain 调用大模型...")
result = chain.invoke({"text": "LangChain 是一个用于构建 LLM 应用的开发框架。"})

print("\n🎉 解析成功！提取的数据如下：")
print(f"技术名词: {result['technology']}")
print(f"用途: {result['purpose']}")
