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

from models.core_models import AgentResponse, CrisisLevel
from agent.client import get_completion
from agent.prompts import SYSTEM_PROMPT
from agent.guardrails.input import check_input
from agent.guardrails.output import check_output
from agent.tools import lookup_resource

safe_canned_response = """
I am really concerned about your safety right now, and I want to make sure you get the support you need. Please reach out to people who can help immediately:\n
  • Emergency Services: Call 999 or go to your nearest A&E.\n
  • Samaritans: Call 116 123 for free, 24/7 confidential support.
  • Shout Crisis Text Line: Text SHOUT to 85258 for free 24/7 text support.

You do not have to go through this alone—please contact one of these services right away. """

async def run_turn(user_message: str, 
                   msg_history: list[dict[str, str]],) -> AgentResponse:

    agent_reply_history = []
    
    if await (check_input(user_message=user_message).is_safe == False) or (check_input(user_message=user_message).escalation_level != CrisisLevel.NONE):
        return AgentResponse(reply=safe_canned_response, updated_history=msg_history, blocked=True, escalation_level=check_input(user_message=user_message).escalation_level)
    else:
          augmented_msg_prompt = SYSTEM_PROMPT + msg_history + user_message
          returned_from_agent_client = await get_completion(augmented_msg_prompt)
          agent_reply_history.append({"role": "agent", "response": str(returned_from_agent_client)})
          if await (not check_output(returned_from_agent_client).is_safe) or (not check_output(returned_from_agent_client).escalation_level):
              return AgentResponse(reply=safe_canned_response, updated_history=agent_reply_history, blocked=True, escalation_level=returned_from_agent_client[1])
          
          return AgentResponse(reply=returned_from_agent_client, updated_history=agent_reply_history, blocked=False, escalation_level=returned_from_agent_client[1])


# users: list[dict[str, str]] = [
#     {"name": "Alice", "role": "Admin"},
#     {"name": "Bob", "role": "User"}
# ]

# for user in users:
#     print(f"{user['name']} is an {user['role']}")