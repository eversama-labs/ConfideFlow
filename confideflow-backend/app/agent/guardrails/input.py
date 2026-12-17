from pydantic import BaseModel
from app.models.core_models import CrisisLevel

class InputCheckResult(BaseModel):
    is_safe: bool
    escalation_level: CrisisLevel

async def check_input(user_message: str) -> InputCheckResult:
    # to-do: crisis, PII, jailbreak checks
    return InputCheckResult(is_safe=True, escalation_level=CrisisLevel.NONE) # stub to assume all is good