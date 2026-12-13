

import asyncio
import time

from models.core_models import UserChatModel

from fastapi import APIRouter, Request

message_history = []

# router = APIRouter(prefix="/chat", tags=["Chat"])
router = APIRouter()

@router.post("/process-input")
async def chat(data: UserChatModel):
    message_history.append(data.chat_input)
    return {"sent_to_server" : f"Chat Input: {data.chat_input}"}


@router.get("/process-input")
async def retrieve_incoming_msgs(request: Request):
    return {"incoming_msgs" : message_history}
