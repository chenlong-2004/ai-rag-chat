"""API 层的 Pydantic 请求/响应模型。"""
from pydantic import BaseModel, Field


class AskRequest(BaseModel):
    question: str
    tone: str = "专业严谨"


class RagRequest(BaseModel):
    question: str


class AskResponse(BaseModel):
    status: str
    question: str
    retrieved_context: str = Field(description="本次回答实际引用的本地资料原文；未命中时为空字符串")
    answer: str


class RagResponse(BaseModel):
    status: str
    retrieved_context: str = Field(description="本次回答实际引用的本地资料原文；未命中时为空字符串")
    answer: str = Field(description="基于资料的答案；未命中时为兜底话术")
