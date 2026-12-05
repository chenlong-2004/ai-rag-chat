"""API 层的 Pydantic 请求/响应模型。"""
from pydantic import BaseModel


class AskRequest(BaseModel):
    question: str
    tone: str = "专业严谨"


class RagRequest(BaseModel):
    question: str


class AskResponse(BaseModel):
    status: str
    question: str
    answer: str


class RagResponse(BaseModel):
    status: str
    retrieved_context: str
    answer: str
