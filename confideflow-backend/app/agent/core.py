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


"""