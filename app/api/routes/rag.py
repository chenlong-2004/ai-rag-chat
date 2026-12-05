"""RAG 接口：POST /ask_rag 与 /ask_rag_langchain（原 server_rag.py、fastapi_langchain_rag.py）。"""
from fastapi import APIRouter

from app.api.schemas import RagRequest, RagResponse
from app.services.rag_service import ask_rag

router = APIRouter(tags=["rag"])


@router.post("/ask_rag")
def ask_rag_route(request: RagRequest) -> RagResponse:
    """字符计分检索版 RAG 问答。"""
    result = ask_rag(request.question, mode="chars")
    return RagResponse(status="success", **result)


@router.post("/ask_rag_langchain")
def ask_rag_langchain_route(request: RagRequest) -> RagResponse:
    """关键词检索版 RAG 问答（LangChain 链）。"""
    result = ask_rag(request.question, mode="keywords")
    return RagResponse(status="success", **result)
