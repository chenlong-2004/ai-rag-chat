"""RAG 问答服务：企业知识库数据与引擎单例。"""
from functools import lru_cache

from app.core.rag import RagEngine

COMPANY_DOCUMENTS = [
    "公司的年假规定：员工入职满一年后，每年享有 5 天带薪年假。满三年后，每年享有 10 天。",
    "公司的报销规定：单次出差餐费补贴上限为 100 元，住宿费上限为 400 元，需保留发票。",
    "公司的打卡规定：每天上午 9 点前打卡，迟到超过 3 次扣除当月全勤奖。",
    "公司的设备规定：程序员入职标配 MacBook Pro 16 寸，显示器可选 27 寸 4K。",
]


@lru_cache
def get_rag_engine() -> RagEngine:
    """RAG 引擎单例：链只构建一次，进程内复用。"""
    return RagEngine(documents=COMPANY_DOCUMENTS)
