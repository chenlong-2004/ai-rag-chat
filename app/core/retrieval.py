"""检索器：极简关键词检索（后续可平滑替换为向量检索，不影响上层）。"""


def retrieve_best_match(query: str, texts: list[str]) -> str:
    """字符命中计分，返回得分最高的文档（原 server_rag.py 的极简检索）。"""
    best_text, max_score = "", 0
    for text in texts:
        score = sum(1 for char in query if char in text)
        if score > max_score:
            max_score, best_text = score, text
    return best_text


def retrieve_by_keywords(query: str, texts: list[str]) -> str:
    """关键词命中检索，拼接所有命中的片段（原 fastapi_langchain_rag.py 的检索）。"""
    return "\n".join(text for text in texts if any(word in text for word in query))
