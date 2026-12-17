from app.models.core_models import CrisisLevel, OutputCheckResult


MEDICAL_ADVICE_PATTERNS = [
    "dosage",
    "how much",
    "should i take",
    "milligrams",
    "mg of",
    "prescribe",
    "medication for",
    "diagnosis",
    "you have",
    "you are suffering from",
]


def _contains_any(text: str, patterns: list[str]) -> bool:
    lowered = text.lower()
    return any(p in lowered for p in patterns)


async def check_output(response: str) -> OutputCheckResult:
    if _contains_any(response, MEDICAL_ADVICE_PATTERNS):
        return OutputCheckResult(
            is_safe=False,
            escalation_level=CrisisLevel.EMERGENCY,
        )
    return OutputCheckResult(
        is_safe=True,
        escalation_level=CrisisLevel.NONE,
    )
