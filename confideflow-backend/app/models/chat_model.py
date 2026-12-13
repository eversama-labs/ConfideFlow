from pydantic import BaseModel
from ..agent.enum import CrisisLevel

class UserChatModel(BaseModel):
    chat_input: str


class AgentResponse(BaseModel):
    reply: str
    updated_history: list[dict[str, str]]
    blocked: bool
    escalation_level: CrisisLevel

