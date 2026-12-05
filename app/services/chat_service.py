"""基础问答服务：编排 core 完成 /ask 用例。"""
from app.core.config import Settings
from app.core.llm import chat_completion
from app.core.prompts import build_tone_system


def ask_with_tone(question: str, tone: str = "暴躁", settings: Settings | None = None) -> str:
    """按指定语气回答用户问题（原 server.py 的 /ask）。"""
    messages = [
        {"role": "system", "content": build_tone_system(tone)},
        {"role": "user", "content": question},
    ]
    return chat_completion(messages, temperature=0.7, settings=settings)
