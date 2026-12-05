"""演示：纯 Python 手动实现文本切分（原 chunking.py 迁移，教学用）。

对比：生产代码用 app.core.chunking.split_text（LangChain 标准切分）。
运行方式（项目根目录）：python -m scripts.demo_chunking
"""
long_text = """
岩芯编录是工程地质勘察的重要环节，其编录效率与成果质量直接影响勘察报告的编制周期。
目前，岩芯编录仍主要依赖地质人员逐箱观察、人工判读和记录，存在单孔编录耗时较长的问题。
本项目依托企业实际岩芯数字化编录需求，研发基于视觉识别的岩芯智能分割与岩性判定系统。
系统包含桌面客户端与手机拍照采集，支持离线部署，适用于岩土工程勘察、地质调查等场景。
在岩性判定模块中，我们引入了置信度校验机制。当视觉模型输出的置信度低于80%时，系统会自动拦截。
被拦截的样本会推送到人工复核界面，由地质专家进行最终确认，从而确保编录成果的准确率。
"""

chunk_size = 50
chunk_overlap = 10

chunks = []
start = 0
while start < len(long_text):
    end = start + chunk_size
    chunk = long_text[start:end]
    chunks.append(chunk.strip())
    start += (chunk_size - chunk_overlap)

print(f"📄 原始文本总长度: {len(long_text)}")
print(f"🍰 切分后得到 {len(chunks)} 个文本块 (Chunks)：\n")

for i, chunk in enumerate(chunks):
    print(f"--- Chunk {i+1} ---")
    print(chunk)
    print()
