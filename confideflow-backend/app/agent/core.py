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

         
agent_loop : input -> (input_guardrails) -> client_api -> (output_guardrails) -> output

"""

from models import AgentResponse
from agent.client import get_completion
# from agent.prompts import SYSTEM_PROMPT
# from agent.guardrails.input import check_input
# from agent.guardrails.output import check_output
# from agent.tools import lookup_resource


async def run_turn(user_message: str, 
                   history: list[dict[str, str]], ) -> AgentResponse:
    pass