# ConfideFlow

A student wellbeing assistant built with a FastAPI backend and a Next.js frontend. It wraps a Moonshot (OpenAI-compatible) LLM with safety guardrails and a tool loop, so students can talk through stress, anxiety, and exam pressure while crisis language is escalated and medical advice is blocked.

## Architecture

```
┌─────────────────────┐      HTTP       ┌─────────────────────────────┐
│  Next.js frontend   │ ◄──────────────► │  FastAPI backend (app/)     │
│  (app/page.tsx)     │                 │                             │
└─────────────────────┘                 │  routers/chat_router.py     │
                                        │       │                     │
                                        │       ▼                     │
                                        │  agent/core.py              │
                                        │  (orchestrates one turn)    │
                                        │       │                     │
                                        │   ┌───┴───┐                 │
                                        │   ▼       ▼                 │
                                        │ input    output              │
                                        │ guardrails                   │
                                        │   │        │                 │
                                        │   ▼        ▼                 │
                                        │ client.py  tools.py          │
                                        │ (Moonshot)                   │
└───────────────────────────────────────┴─────────────────────────────┘
```

## Main files

| File | Purpose |
|------|---------|
| `confideflow-backend/app/main.py` | FastAPI app factory, CORS, router registration. |
| `confideflow-backend/app/routers/chat_router.py` | `POST /chat` endpoint. Accepts `chat_input` + `history`, returns `AgentResponse`. |
| `confideflow-backend/app/agent/core.py` | One-turn agent loop: input guardrail → LLM call → optional tool loop → output guardrail → response. |
| `confideflow-backend/app/agent/client.py` | Thin async Moonshot client using the OpenAI SDK. |
| `confideflow-backend/app/agent/prompts.py` | System prompt that sets the wellbeing persona and safety framing. |
| `confideflow-backend/app/agent/tools.py` | Tool schemas and implementations (`log_mood`, `get_resources`). |
| `confideflow-backend/app/agent/guardrails/input.py` | Input safety checks: crisis keywords, prompt-injection heuristics, PII stripping. |
| `confideflow-backend/app/agent/guardrails/output.py` | Output safety checks: blocks medical diagnosis / dosage advice. |
| `confideflow-backend/app/models/core_models.py` | Pydantic models: `UserChatModel`, `AgentResponse`, `CrisisLevel`, guardrail results. |
| `confideflow-backend/app/config.py` | Pydantic Settings for `MOONSHOT_API_KEY`, base URL, model. |
| `confideflow-frontend/app/page.tsx` | Chat UI that calls `POST /chat` and renders replies. |

## Guardrails

Guardrails run around every LLM call and are the headline safety feature.

### Input guardrail (`agent/guardrails/input.py`)

Runs before the LLM sees the message.

1. **PII stripping** — email addresses, UK phone numbers, postcodes, and NHS numbers are redacted with `[..._REDACTED]` placeholders so no personal data reaches the model.
2. **Crisis detection** — messages containing self-harm, suicide, or severe hopelessness keywords short-circuit the turn and return a fixed escalation response with professional helplines.
3. **Prompt-injection heuristics** — common jailbreak / instruction-override phrases are rejected before they reach the model.

### Output guardrail (`agent/guardrails/output.py`)

Runs on the LLM’s reply before it is shown to the user.

- Detects medical diagnosis, dosage advice, and medication recommendations.
- If detected, the reply is replaced with a safe canned escalation response.

### Crisis escalation

When a crisis is detected, the agent never calls the LLM. It immediately returns:

- `blocked: true`
- `escalation_level: CrisisLevel.EMERGENCY`
- A fixed signposting message listing emergency services, Samaritans, and Shout.

## Running locally

Backend:

```bash
cd confideflow-backend
infisical run --env=dev -- uvicorn app.main:app --reload --port 8000
```

Frontend:

```bash
cd confideflow-frontend
npm run dev
```

Open http://localhost:3000.
