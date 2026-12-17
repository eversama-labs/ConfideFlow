from pydantic import BaseModel

from enum import Enum

class CrisisLevel(Enum):
    NONE = "crisis_none"
    SELF_HARM_RISK = "crisis_self_harm_risk"
    EMERGENCY = "crisis_emergency"

class UserChatModel(BaseModel):
    chat_input: str
    history: list[dict[str, str]] = []


class AgentResponse(BaseModel):
    reply: str
    updated_history: list[dict[str, str]]
    blocked: bool
    escalation_level: CrisisLevel


class InputCheckResult(BaseModel):
    is_safe: bool
    escalation_level: CrisisLevel
    sanitized_message: str


class OutputCheckResult(BaseModel):
    is_safe: bool
    escalation_level: CrisisLevel

