"""基础问答服务：/ask 先检索本地知识库，再按指定语气回答。"""
from app.core.config import Settings
from app.core.llm import chat_completion
from app.core.prompts import FALLBACK_ANSWER, build_rag_tone_system
from app.services.rag_service import get_rag_engine
from app.utils.logger import logger


def ask_with_tone(question: str, tone: str = "专业严谨", settings: Settings | None = None) -> dict:
    """检索本地资料后回答；未命中时返回兜底话术，不调用大模型。"""
    context = get_rag_engine().retrieve(question, mode="chars").strip()
    logger.info("[/ask] 检索结果 question=%r -> %s", question, context or "（未命中，走兜底话术）")
    if not context:
        return {"retrieved_context": "", "answer": FALLBACK_ANSWER}
    messages = [
        {"role": "system", "content": build_rag_tone_system(tone, context)},
        {"role": "user", "content": question},
    ]
    answer = chat_completion(messages, temperature=0.7, settings=settings)
    return {"retrieved_context": context, "answer": answer}
