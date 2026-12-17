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
from app.models.core_models import AgentResponse, CrisisLevel
from app.agent.client import get_completion, MODEL
from app.agent.prompts import SYSTEM_PROMPT
from app.agent.guardrails.input import check_input
from app.agent.guardrails.output import check_output
from app.agent.tools import lookup_resource

safe_canned_response = """
I am really concerned about your safety right now, and I want to make sure you get the support you need. Please reach out to people who can help immediately:\n
  • Emergency Services: Call 999 or go to your nearest A&E.\n
  • Samaritans: Call 116 123 fogitr free, 24/7 confidential support.
  • Shout Crisis Text Line: Text SHOUT to 85258 for free 24/7 text support.

You do not have to go through this alone—please contact one of these services right away. """

async def run_turn(user_message: str, 
                   msg_history: list[dict[str, str]],) -> AgentResponse:

    agent_reply_history = []

    input_result = await check_input(user_message=user_message)
    
    if (input_result.is_safe == False) or (input_result.escalation_level != CrisisLevel.NONE):
        return AgentResponse(reply=safe_canned_response, updated_history=msg_history, blocked=True, escalation_level=input_result.escalation_level)
    else:
          messages = [
               {"role": "system",
                "content": SYSTEM_PROMPT},
                *msg_history,
                {"role": "user", "content": user_message}
          ]
          augmented_msg_prompt =  messages
          returned_from_agent_client = await get_completion(augmented_msg_prompt, model=MODEL)
          agent_reply_history.append({"role": "assistant", "content": str(returned_from_agent_client)})
          output_result = await check_output(returned_from_agent_client)
          if (not output_result.is_safe) or (output_result.escalation_level != CrisisLevel.NONE):
              return AgentResponse(reply=safe_canned_response, updated_history=agent_reply_history, blocked=True, escalation_level=output_result.escalation_level)
          
          return AgentResponse(reply=returned_from_agent_client, updated_history=agent_reply_history, blocked=False, escalation_level=output_result.escalation_level)

