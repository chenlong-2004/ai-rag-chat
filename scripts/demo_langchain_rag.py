"""演示：命令行版 LangChain RAG 问答（原 langchain_rag.py 迁移）。

运行方式（项目根目录）：python -m scripts.demo_langchain_rag
"""
from app.core.chunking import split_text
from app.core.rag import RagEngine

long_text = """
公司的年假规定：员工入职满一年后，每年享有 5 天带薪年假。满三年后，每年享有 10 天。
公司的报销规定：单次出差餐费补贴上限为 100 元，住宿费上限为 400 元，需保留发票。
公司的打卡规定：每天上午 9 点前打卡，迟到超过 3 次扣除当月全勤奖。
公司的设备规定：程序员入职标配 MacBook Pro 16 寸，显示器可选 27 寸 4K。
"""

docs = split_text(long_text, chunk_size=40, chunk_overlap=10)
print(f"✅ 成功切分为 {len(docs)} 个碎片！")
engine = RagEngine(documents=[d.page_content for d in docs])

query = "出差去外地住宿能报销多少钱？"
print(f"\n👨‍💻 员工提问：{query}")

result = engine.answer(query, mode="keywords")
print(f"📚 检索到的参考资料：\n{result['retrieved_context']}")
print(f"\n🤖 AI 客服回答：\n{result['answer']}")
