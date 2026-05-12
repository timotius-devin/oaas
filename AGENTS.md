# AGENTS.md — Overthinking-as-a-Service

## Source of truth

`overthinking_as_a_service_sdd.md` is the authoritative spec. Read it before any work.

## Project status

No code exists yet. Everything is built from the SDD. Follow milestones in order.

## Setup & run

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

## Test

```bash
pytest
```

## Stack

| Layer | Tech |
|-------|------|
| Language | Python 3.11+ |
| UI | Streamlit |
| Orchestration | LangGraph |
| LLM Framework | LangChain |
| MCP | `mcp` Python SDK / FastMCP; client via `langchain-mcp-adapters` |
| DB | SQLite via SQLAlchemy |
| Validation | Pydantic |
| Testing | pytest |
| LLM providers | OpenAI-compatible, Anthropic, Ollama, Datasaur |

## Critical constraints

- **Local-first only.** No auth, no SaaS, no hosting, no CI.
- **Google Calendar is read-only** (`calendar.readonly` scope). Never write/edit/delete calendar events.
- **No bank/spending/payment access.**
- **No arbitrary shell or browser MCP tools.**
- Credentials must not be committed. See `.gitignore` in SDD §8.2.
- Every LLM output must be Pydantic-validated with one retry on failure.
- Do not return raw unvalidated LLM text.

## Agent node pattern

Every agent node must follow this structure:

```python
def agent_node(state: OverthinkState) -> dict:
    # 1. start trace
    # 2. load prompt from prompts/<agent>.md
    # 3. call llm.generate_json(system_prompt, user_prompt, OutputSchema)
    # 4. validate with Pydantic, retry once on failure
    # 5. persist agent run to agent_runs table
    # 6. append trace entry
    # 7. return {"<agent>_output": output.model_dump()}
```

Prompts live in `prompts/*.md` — keep agent logic and prompt text separate.

## Tool node pattern

```python
# 1. start timer
# 2. call MCP tool
# 3. validate/sanitise output
# 4. persist tool call to tool_calls table
# 5. append trace
# 6. return partial state update
```

## LLM provider

Switchable via `LLM_PROVIDER` env var. All providers implement `LLMProvider` ABC with `generate_json()` and `generate_text()`. Datasaur provider is OpenAI-compatible — treat it as such.

## Graph constraints

- `MAX_GRAPH_STEPS=20` hard cap
- Agent-level streaming (not token-level) — UI shows per-agent status
- Specialist agents should be structured for future parallel execution even if V1 runs sequentially
- Conditional routing: Planner decides which agents/tools to run; agents always run: emotional, future_regret, practical_adult, existential

## Directory ownership

- `app.py` — Streamlit entrypoint (no business logic)
- `graph/workflow.py` — LangGraph graph definition and nodes
- `agents/` — one file per agent, each exports a node function
- `llm/` — provider interface + implementations
- `mcp_servers/` — MCP server implementations (calendar, weather, memory)
- `mcp_client/` — MCP client loading and tool registry
- `tools/` — underlying tool logic called by MCP servers
- `memory/` — SQLAlchemy models + repository
- `schemas/` — Pydantic models: inputs, outputs, state
- `prompts/` — prompt templates per agent, one `.md` each
- `observability/` — tracing and token logging
- `tests/unit/`, `tests/integration/`, `tests/agent/`

## Monorepo context

This project lives inside a personal monorepo at `1 Personal project/`. OaaS is one of several projects. Do not modify sibling projects.

## Safety

- If user query relates to medical, legal, financial, or safety-critical decisions: still analyse but recommend professional advice.
- Existential agent must be funny but not mean, dark, or clinical.
- Emotional agent must not diagnose or shame.
