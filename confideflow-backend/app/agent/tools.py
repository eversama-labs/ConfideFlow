



TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "log_mood",
            "description": "Log the user's current mood and its intensity",
            "parameters": {
                "type": "object",
                "properties": {
                    "mood": {"type": "string"},
                    "intensity": {
                        "type": "integer",
                        "minimum": 1,
                        "maximum": 10
                    },
                },
                "required": ["mood", "intensity"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "get_resources",
            "description": "Fetch wellbeing resources for a given topic",
            "parameters": {
                "type": "object",
                "properties": {
                    "topic": {"type": "string"},
                },
                "required": ["topic"],
            },
        },
    },
]


async def log_mood(mood: str, intensity: int) -> str:
    return f"Mood {mood} with intensity {intensity} logged."




async def get_resources(topic: str) -> str:
    return f"Here are some resources about {topic}."

