"""检索器：本地资料加载与极简关键词检索（后续可平滑替换为向量检索）。"""
from pathlib import Path

from app.exceptions import RetrievalError

MIN_MATCH_SCORE = 2  # 字符计分检索的最低命中分，低于此分视为未检索到


def load_documents(path: str | Path) -> list[str]:
    """从文本文件加载知识库文档：每行一条规定，自动过滤空行。"""
    file = Path(path)
    if not file.is_file():
        raise RetrievalError(f"知识库文件不存在: {file}")
    lines = [line.strip() for line in file.read_text(encoding="utf-8").splitlines() if line.strip()]
    if not lines:
        raise RetrievalError(f"知识库文件为空: {file}")
    return lines


def retrieve_best_match(query: str, texts: list[str], min_score: int = MIN_MATCH_SCORE) -> str:
    """字符命中计分，返回得分最高的文档；得分不足视为未命中，返回空串。

    出现在所有文档中的字（如“公司”）没有区分度，不参与计分。
    """
    doc_count = len(texts)
    best_text, max_score = "", 0
    for text in texts:
        score = 0
        for char in set(query):
            if char not in text:
                continue
            if sum(1 for t in texts if char in t) == doc_count:
                continue
            score += 1
        if score > max_score:
            max_score, best_text = score, text
    return best_text if max_score >= min_score else ""


def retrieve_by_keywords(query: str, texts: list[str]) -> str:
    """关键词命中检索，拼接所有命中的片段。

    出现在所有文档中的字（如“公司”）没有区分度，不参与匹配。
    """
    doc_count = len(texts)
    words = [
        char for char in set(query)
        if sum(1 for t in texts if char in t) != doc_count
    ]
    if not words:
        return ""
    return "\n".join(text for text in texts if any(word in text for word in words))
