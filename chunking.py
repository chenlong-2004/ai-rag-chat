# 这就是你的“500页PDF”的简化版
long_text = """
岩芯编录是工程地质勘察的重要环节，其编录效率与成果质量直接影响勘察报告的编制周期。
目前，岩芯编录仍主要依赖地质人员逐箱观察、人工判读和记录，存在单孔编录耗时较长的问题。
本项目依托企业实际岩芯数字化编录需求，研发基于视觉识别的岩芯智能分割与岩性判定系统。
系统包含桌面客户端与手机拍照采集，支持离线部署，适用于岩土工程勘察、地质调查等场景。
在岩性判定模块中，我们引入了置信度校验机制。当视觉模型输出的置信度低于80%时，系统会自动拦截。
被拦截的样本会推送到人工复核界面，由地质专家进行最终确认，从而确保编录成果的准确率。
"""

# 1. 设定切分参数
chunk_size = 50   # 每一个碎片大概 50 个字符
chunk_overlap = 10 # 相邻的两个碎片，要有 10 个字符的重合（防止一句话被硬生生切断，导致语义丢失）

# 2. 开始切分
chunks = []
start = 0
while start < len(long_text):
    # 截取一段
    end = start + chunk_size
    chunk = long_text[start:end]
    chunks.append(chunk.strip())
    # 往后移动，注意要减去重合部分
    start += (chunk_size - chunk_overlap)

# 3. 打印结果
print(f"📄 原始文本总长度: {len(long_text)}")
print(f"🍰 切分后得到 {len(chunks)} 个文本块 (Chunks)：\n")

for i, chunk in enumerate(chunks):
    print(f"--- Chunk {i+1} ---")
    print(chunk)
    print()