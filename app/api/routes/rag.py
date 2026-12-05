"""RAG 接口：POST /ask_rag 与 /ask_rag_langchain（原 server_rag.py、fastapi_langchain_rag.py）。"""
from typing import Annotated

from fastapi import APIRouter, Depends

from app.api.deps import get_rag_engine_dep
from app.api.schemas import RagRequest, RagResponse
from app.core.rag import RagEngine

router = APIRouter(tags=["rag"])


@router.post("/ask_rag")
def ask_rag(
    request: RagRequest,
    engine: Annotated[RagEngine, Depends(get_rag_engine_dep)],
) -> RagResponse:
    """字符计分检索版 RAG 问答。"""
    result = engine.answer(request.question, mode="chars")
    return RagResponse(status="success", **result)


@router.post("/ask_rag_langchain")
def ask_rag_langchain(
    request: RagRequest,
    engine: Annotated[RagEngine, Depends(get_rag_engine_dep)],
) -> RagResponse:
    """关键词检索版 RAG 问答（LangChain 链）。"""
    result = engine.answer(request.question, mode="keywords")
    return RagResponse(status="success", **result)
