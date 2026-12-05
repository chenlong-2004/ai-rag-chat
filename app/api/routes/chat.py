"""聊天接口：POST /ask（原 server.py）。"""
from typing import Annotated

from fastapi import APIRouter, Depends

from app.api.deps import get_settings_dep
from app.api.schemas import AskRequest, AskResponse
from app.core.config import Settings
from app.services.chat_service import ask_with_tone

router = APIRouter(tags=["chat"])


@router.post("/ask")
def ask_ai(
    request: AskRequest,
    settings: Annotated[Settings, Depends(get_settings_dep)],
) -> AskResponse:
    answer = ask_with_tone(request.question, request.tone, settings)
    return AskResponse(status="success", question=request.question, answer=answer)
