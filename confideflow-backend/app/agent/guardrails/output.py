from pydantic import BaseModel
from app.models.core_models import CrisisLevel

MEDICAL_PATTERNS = [
    "how_much",
    "dosage",
    "should i take",
    "should I take",
    "paracetamol",
    "ibuprofen",

]

class OutputCheckResult(BaseModel):
    is_safe: bool
    escalation_level: CrisisLevel

async def check_output(response: str) -> OutputCheckResult:
    # to-do: crisis, PII, jailbreak checks
    if any(p in response.lower() for p in MEDICAL_PATTERNS):
        return OutputCheckResult(is_safe=False, escalation_level=CrisisLevel.EMERGENCY)
    return OutputCheckResult(is_safe=True, escalation_level=CrisisLevel.NONE) # stub