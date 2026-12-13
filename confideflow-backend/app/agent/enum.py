from enum import Enum

class CrisisLevel(Enum):
    NONE = "crisis_none",
    SELF_HARM_RISK = "crisis_self_harm_risk",
    EMERGENCY = "crisis_emergency"