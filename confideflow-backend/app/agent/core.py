"""
the orchestration layer:
       • Owns the “agent loop” for a
         single turn: take user input →
         run input guardrails → build the
         prompt/messages → call client.py
         → run output guardrails → return
         a response.
       • It knows about agent/prompts.py,
         agent/tools.py, and
         agent/guardrails/.
       • It should still be a plain Python
         module with no FastAPI imports.
       • The HTTP layer
         (routers/chat_router.py) will
         call into services/, and
         services/ will call into
         agent/core.py.


run_turn(agent response): agent_loop : input -> (input_guardrails) -> client_api -> (output_guardrails) -> output

"""

import json

from app.models.core_models import AgentResponse, CrisisLevel
from app.agent.client import get_completion, MODEL
from app.agent.prompts import SYSTEM_PROMPT
from app.agent.guardrails.input import check_input
from app.agent.guardrails.output import check_output
from app.agent.tools import get_resources, log_mood, TOOLS

safe_canned_response = """
I am really concerned about your safety right now, and I want to make sure you get the support you need. Please reach out to people who can help immediately:

  • Emergency Services: Call 999 or go to your nearest A&E.
  • Samaritans: Call 116 123 for free, 24/7 confidential support.
  • Shout Crisis Text Line: Text SHOUT to 85258 for free 24/7 text support.

You do not have to go through this alone—please contact one of these services right away. """


async def run_turn(user_message: str,
                   msg_history: list[dict[str, str]],) -> AgentResponse:

    input_result = await check_input(user_message=user_message)

    if (input_result.is_safe == False) or (input_result.escalation_level != CrisisLevel.NONE):
        return AgentResponse(
            reply=safe_canned_response,
            updated_history=msg_history,
            blocked=True,
            escalation_level=input_result.escalation_level,
        )

    messages = [
        {"role": "system", "content": SYSTEM_PROMPT},
        *msg_history,
        {"role": "user", "content": input_result.sanitized_message},
    ]

    response = await get_completion(messages, model=MODEL, tools=TOOLS)

    if response.choices[0].message.tool_calls:
        messages.append(response.choices[0].message)
        for tool_call in response.choices[0].message.tool_calls:
            name = tool_call.function.name
            args = json.loads(tool_call.function.arguments)
            if name == "log_mood":
                result = await log_mood(**args)
            elif name == "get_resources":
                result = await get_resources(**args)
            else:
                result = "Unknown tool"
            messages.append({
                "role": "tool",
                "tool_call_id": tool_call.id,
                "content": result,
            })
        response = await get_completion(messages, model=MODEL, tools=TOOLS)

    reply = response.choices[0].message.content

    output_result = await check_output(reply)
    if (not output_result.is_safe) or (output_result.escalation_level != CrisisLevel.NONE):
        return AgentResponse(
            reply=safe_canned_response,
            updated_history=msg_history,
            blocked=True,
            escalation_level=output_result.escalation_level,
        )

    updated_history = msg_history + [
        {"role": "user", "content": input_result.sanitized_message},
        {"role": "assistant", "content": reply},
    ]

    return AgentResponse(
        reply=reply,
        updated_history=updated_history,
        blocked=False,
        escalation_level=output_result.escalation_level,
    )
