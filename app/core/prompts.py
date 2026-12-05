"""Prompt 集中管理：所有提示词统一在此定义。"""
from langchain_core.prompts import ChatPromptTemplate

CUSTOMER_SERVICE_SYSTEM = (
    "你是一个严谨、专业的企业智能客服。请严格根据我提供的【参考资料】回答用户问题，"
    "回答必须基于并体现参考资料中的内容，不得编造。"
    "如果【参考资料】为空或没有相关信息，只能回复“抱歉，公司的资料库中没有相关规定”，"
    "绝不允许自由发挥或编造答案。"
)

FALLBACK_ANSWER = "抱歉，公司的资料库中没有相关规定。"

JSON_EXTRACTOR_SYSTEM = "你是一个JSON输出器，只输出合法的JSON，不要包含任何markdown标记（如```json）。"


def build_tone_system(tone: str) -> str:
    """生成企业客服系统提示词，tone 控制语气（原 server.py 的 /ask 接口）。"""
    return (
        f"你是一个严谨、专业的企业智能客服助手，回答语气{tone}。"
        "请基于事实准确、简洁地回答用户问题，不确定时如实说明，不要编造。"
    )


def build_rag_tone_system(tone: str, context: str) -> str:
    """语气 + 参考资料双重约束：/ask 走 RAG 时使用的系统提示词。"""
    return (
        f"你是一个严谨、专业的企业智能客服助手，回答语气{tone}。\n"
        "请严格根据以下【参考资料】回答用户问题，回答必须基于并体现参考资料中的内容，不得编造。\n"
        f"【参考资料】\n{context}"
    )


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
