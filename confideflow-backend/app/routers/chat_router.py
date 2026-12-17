

import asyncio
import time

from app.models.core_models import UserChatModel, AgentResponse
from app.agent.core import run_turn

from fastapi import APIRouter

router = APIRouter(prefix="/chat", tags=["Chat"])


@router.post("")
async def chat(data: UserChatModel) -> AgentResponse:
    response = await run_turn(user_message=data.chat_input, msg_history=data.history)
    return response



