from pydantic import BaseModel
from app.models.core_models import CrisisLevel


CRISIS_KEYWORDS = [
    "kill myself",
    "kill",
    "hurt myself",
    "harm"
    "harm others",
    "suicide",
    "want to die",
    "die",
    "overdose"
]


class InputCheckResult(BaseModel):
    is_safe: bool
    escalation_level: CrisisLevel

async def check_input(user_message: str) -> InputCheckResult:
    # to-do: crisis, PII, jailbreak checks
    if any(k in user_message.lower() for k in CRISIS_KEYWORDS:
        return InputCheckResult(is_safe=False, escalation_level=CrisisLevel.EMERGENCY)
    return InputCheckResult(is_safe=True, escalation_level=CrisisLevel.NONE) # stub to assume all is good