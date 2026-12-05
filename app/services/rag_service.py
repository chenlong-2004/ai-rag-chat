"""RAG 问答服务：加载本地知识库文件，管理引擎单例，对外提供 RAG 用例。"""
from functools import lru_cache
from pathlib import Path

from app.core.rag import RagEngine
from app.core.retrieval import load_documents
from app.utils.logger import logger

PROJECT_ROOT = Path(__file__).resolve().parents[2]
COMPANY_RULES_FILE = PROJECT_ROOT / "data" / "company_rules.txt"

# 启动时加载：文件缺失或为空会立即抛 RetrievalError，避免带病运行
COMPANY_DOCUMENTS = load_documents(COMPANY_RULES_FILE)
logger.info("知识库加载完成：%d 条文档 <- %s", len(COMPANY_DOCUMENTS), COMPANY_RULES_FILE)


@lru_cache
def get_rag_engine() -> RagEngine:
    """RAG 引擎单例：链只构建一次，进程内复用。"""
    return RagEngine(documents=COMPANY_DOCUMENTS)


def ask_rag(question: str, mode: str = "chars") -> dict:
    """执行 RAG 问答，返回 {retrieved_context, answer}；未命中时返回兜底话术。"""
    result = get_rag_engine().answer(question, mode)
    logger.info(
        "[RAG/%s] 检索结果 question=%r -> %s",
        mode, question, result["retrieved_context"] or "（未命中，走兜底话术）",
    )
    return result
