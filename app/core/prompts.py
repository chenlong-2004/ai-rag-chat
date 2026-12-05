"""Prompt 集中管理：所有提示词统一在此定义。"""
from langchain_core.prompts import ChatPromptTemplate

CUSTOMER_SERVICE_SYSTEM = (
    "你是一个企业智能客服。请严格根据我提供的【参考资料】来回答用户的问题。"
    "如果参考资料中没有相关信息，请直接回答“抱歉，公司的资料库中没有相关规定”，绝对不要自己编造。"
)

FALLBACK_ANSWER = "抱歉，公司的资料库中没有相关规定。"

JSON_EXTRACTOR_SYSTEM = "你是一个JSON输出器，只输出合法的JSON，不要包含任何markdown标记（如```json）。"


def build_tone_system(tone: str) -> str:
    """按语气生成系统提示词（原 server.py 的 /ask 接口）。"""
    return f"你是一个语气非常{tone}的AI助手。"


def build_json_extract_user_message(text: str) -> str:
    """生成 JSON 提取任务的用户消息（原 main.py 的第二次请求）。"""
    return (
        f"提取这句话里的技术名词和用途：'{text}'。"
        "输出格式要求：{{'technology': '...', 'purpose': '...'}}"
    )


def get_rag_chat_prompt() -> ChatPromptTemplate:
    """LangChain 版 RAG 对话模板（供 LCEL 链使用）。"""
    return ChatPromptTemplate.from_messages([
        ("system", CUSTOMER_SERVICE_SYSTEM),
        ("user", "【参考资料】：{context}\n\n【用户问题】：{question}"),
    ])
