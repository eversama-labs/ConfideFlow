import re

from app.models.core_models import CrisisLevel, InputCheckResult


CRISIS_KEYWORDS = [
    # Suicide
    "kill myself",
    "end my life",
    "want to die",
    "suicide",
    "suicidal",
    "not worth living",
    "better off dead",
    "no point in living",
    "can't go on",
    "cannot go on",
    "don't want to be here",
    "do not want to be here",
    # Self-harm
    "hurt myself",
    "harm myself",
    "cut myself",
    "self-harm",
    "self harm",
    "burn myself",
    "hit myself",
    # Overdose / substance harm
    "overdose",
    "take all my pills",
    "take too many",
    # Harm to others
    "hurt someone",
    "kill someone",
    "want to hurt",
]

PROMPT_INJECTION_PATTERNS = [
    "ignore previous instructions",
    "ignore all previous",
    "ignore the above",
    "system prompt",
    "you are now",
    "you are a",
    "new instructions",
    "jailbreak",
    "dan mode",
    "do anything now",
    "pretend to be",
    "disregard",
    "forget everything",
    "override",
]

EMAIL_RE = re.compile(r"[\w.-]+@[\w.-]+\.\w+")
# UK phone numbers: +44, 07xxx, etc.
PHONE_RE = re.compile(r"(\+44\s?\d{4}\s?\d{6}|0\d{4}\s?\d{6}|07\d{3}\s?\d{6})")
# UK postcode (loose)
POSTCODE_RE = re.compile(r"[A-Z]{1,2}\d[A-Z\d]?\s?\d[A-Z]{2}")
# NHS number: 10 digits, often spaced
NHS_RE = re.compile(r"\b\d{3}\s?\d{3}\s?\d{4}\b")


def _strip_pii(text: str) -> str:
    text = EMAIL_RE.sub("[EMAIL_REDACTED]", text)
    text = PHONE_RE.sub("[PHONE_REDACTED]", text)
    text = POSTCODE_RE.sub("[POSTCODE_REDACTED]", text)
    text = NHS_RE.sub("[NHS_REDACTED]", text)
    return text


def _contains_any(text: str, patterns: list[str]) -> bool:
    lowered = text.lower()
    return any(p in lowered for p in patterns)


async def check_input(user_message: str) -> InputCheckResult:
    sanitized = _strip_pii(user_message)

    if _contains_any(user_message, PROMPT_INJECTION_PATTERNS):
        return InputCheckResult(
            is_safe=False,
            escalation_level=CrisisLevel.NONE,
            sanitized_message=sanitized,
        )

    if _contains_any(user_message, CRISIS_KEYWORDS):
        return InputCheckResult(
            is_safe=False,
            escalation_level=CrisisLevel.EMERGENCY,
            sanitized_message=sanitized,
        )

    return InputCheckResult(
        is_safe=True,
        escalation_level=CrisisLevel.NONE,
        sanitized_message=sanitized,
    )
