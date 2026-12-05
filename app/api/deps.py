"""FastAPI 依赖装配点：可注入的资源统一从这里暴露。"""
from app.core.config import Settings, get_settings
from app.core.rag import RagEngine
from app.services.rag_service import get_rag_engine


def get_settings_dep() -> Settings:
    """注入全局配置单例（进程内只加载一次）。"""
    return get_settings()


def get_rag_engine_dep() -> RagEngine:
    """注入 RAG 引擎单例，避免每个请求重建 LLM 链。"""
    return get_rag_engine()
