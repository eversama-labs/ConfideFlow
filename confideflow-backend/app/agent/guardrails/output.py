from pydantic import BaseModel
from app.models.core_models import CrisisLevel

class OutputCheckResult(BaseModel):
    is_safe: bool
    escalation_level: CrisisLevel

async def check_output(response: str) -> OutputCheckResult:
    # to-do: crisis, PII, jailbreak checks
    return OutputCheckResult(is_safe=True, escalation_level=CrisisLevel.NONE) # stub