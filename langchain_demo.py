import os
from dotenv import load_dotenv
# 导入 LangChain 的核心积木
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import JsonOutputParser

# 1. 加载密钥
load_dotenv()
api_key = os.getenv("DEEPSEEK_API_KEY")

# 2. 组装积木一：模型（告诉 LangChain，我们要连 DeepSeek）
# 注意：这里我们用 ChatOpenAI 这个类，但通过 base_url 把它指向了 DeepSeek
llm = ChatOpenAI(
    api_key=api_key,
    base_url="https://api.deepseek.com",
    model="deepseek-chat",
    temperature=0.1
)

# 3. 组装积木二：提示词模板（Prompt Template）
# 你以前是用 f-string 拼字符串，现在用 LangChain 的标准模板
prompt = ChatPromptTemplate.from_messages([
    ("system", "你是一个JSON输出器，只输出合法的JSON，不要包含任何markdown标记。"),
    ("user", "提取这句话里的技术名词和用途：'{text}'。输出格式要求：{{'technology': '...', 'purpose': '...'}}")
])

# 4. 组装积木三：输出解析器（逼着模型吐 JSON，并自动帮你转成 Python 字典）
parser = JsonOutputParser()

# 5. 把积木拼起来！这就是 LangChain 最著名的 "链（Chain）" 语法
chain = prompt | llm | parser

# 6. 运行
print(">>> 正在通过 LangChain 调用大模型...")
result = chain.invoke({"text": "LangChain 是一个用于构建 LLM 应用的开发框架。"})

print("\n🎉 解析成功！提取的数据如下：")
print(f"技术名词: {result['technology']}")
print(f"用途: {result['purpose']}")