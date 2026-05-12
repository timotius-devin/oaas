# Software Design Document: Overthinking-as-a-Service

## 0. Instruction to Coding Agent

You are building a local-first Python application called **Overthinking-as-a-Service**.

This is a personal AI app that uses **LangGraph**, **LangChain**, **MCP**, **Streamlit**, and **SQLite** to massively over-analyse small life decisions in a funny but genuinely useful way.

The project must demonstrate:

- LangGraph orchestration
- Multi-agent workflow design
- MCP tool integration
- Agent-level streaming
- Persistent memory
- Structured outputs
- Reflection loops
- Observability
- Testing
- Clean local-first architecture

Do **not** build a SaaS product.  
Do **not** add authentication.  
Do **not** add bank/spending integrations.  
Do **not** add calendar write permissions.  
Do **not** over-engineer infrastructure.

The final app should run locally with:

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

---

## 1. Product Summary

### 1.1 Name

**Overthinking-as-a-Service**

### 1.2 Tagline

> An unnecessarily sophisticated AI system for tiny life decisions.

### 1.3 Core Concept

The user submits a small decision they are overthinking, for example:

```text
Should I buy bubble tea tonight?
Should I go to this networking event?
Should I buy another mechanical keyboard?
Should I text this person back now?
Should I skip gym today?
```

The system then:

1. Classifies the decision.
2. Routes it through relevant agents.
3. Uses MCP tools when context is useful.
4. Makes the agents debate.
5. Runs a reflection pass.
6. Produces a funny but actionable verdict.
7. Stores the decision in memory for future pattern detection.

---

## 2. Product Goals

### 2.1 Primary Goal

Build a local-first personal decision analysis app that demonstrates advanced agentic architecture in a simple, silly, memorable product wrapper.

### 2.2 Technical Goals

The app must demonstrate:

| Capability | Required |
|---|---|
| LangGraph workflow orchestration | Yes |
| Conditional routing | Yes |
| Agent-level streaming | Yes |
| Multi-agent decomposition | Yes |
| MCP tool integration | Yes |
| Persistent SQLite memory | Yes |
| Google Calendar read-only integration | Yes |
| Weather integration | Yes |
| Structured agent outputs | Yes |
| Reflection/evaluation loop | Yes |
| Observability and audit logs | Yes |
| Unit, integration, and agent tests | Yes |

### 2.3 Non-Goals

Do not build:

- Multi-user authentication
- SaaS hosting
- Payment system
- Gmail integration
- Bank/spending integration
- Calendar write capability
- Arbitrary shell MCP tool
- Browser automation
- File-system-wide access
- Complex React frontend

---

## 3. User Experience

### 3.1 Primary User Story

As a user,  
I want to submit a small decision I am overthinking,  
so that an overly serious AI system can analyse it from multiple angles and give me a useful, funny recommendation.

### 3.2 Example User Flow

#### Input

```text
Decision:
Should I go to this networking event tonight?

Context:
It might be useful for job search, but I’m tired.

Energy:
4/10

Stress:
7/10

Social battery:
3/10

Willingness to spend:
5/10

Current leaning:
Probably no
```

#### System Flow

```text
Planner Agent
→ Social Battery Agent
→ Emotional Agent
→ Future Regret Agent
→ Practical Adult Agent
→ Calendar MCP Tool
→ Weather MCP Tool
→ Debate Agent
→ Reflection Agent
→ Final Verdict Agent
→ Memory Write
```

#### Example Final Output

```text
Recommendation:
Skip it, unless there is one specific person you genuinely want to meet.

Confidence:
81%

Reasoning:
Your social battery is low, your stress is high, and tomorrow’s calendar is already dense.

Future Regret Forecast:
Low regret if skipped.
Moderate regret if attended.

Brutal Truth:
You are not “missing opportunities”.
You are tired.
```

---

## 4. Application Scope

### 4.1 MVP Scope

The MVP must include:

- Streamlit UI
- Local SQLite database
- LangGraph workflow
- Multi-provider LLM abstraction
- Real MCP servers
- Google Calendar read-only MCP
- Weather MCP
- Memory MCP
- Agent streaming
- Graph trace visibility
- Test suite
- README and setup docs

### 4.2 Runtime Mode

The app is **local-only**.

The coding agent must not prepare public hosting unless explicitly asked later.

---

## 5. Technical Stack

### 5.1 Required Stack

| Layer | Technology |
|---|---|
| Language | Python 3.11+ |
| UI | Streamlit |
| Orchestration | LangGraph |
| LLM Framework | LangChain |
| MCP | Official MCP Python SDK and/or FastMCP |
| MCP Client Adapter | langchain-mcp-adapters |
| Database | SQLite |
| ORM | SQLAlchemy |
| Validation | Pydantic |
| Testing | pytest |
| Env Config | python-dotenv |
| Calendar | Google Calendar API |
| Weather | Open-Meteo or similarly free no-key weather API |

---

## 6. Architecture Overview

### 6.1 High-Level Architecture

```text
Streamlit UI
    ↓
Decision Submission Controller
    ↓
LangGraph Workflow
    ↓
Planner Agent
    ↓
Conditional Agent Routing
    ↓
Specialist Agents
    ↓
MCP Tool Calls
    ↓
Debate Agent
    ↓
Reflection Agent
    ↓
Final Verdict Agent
    ↓
SQLite Memory Store
```

### 6.2 System Components

| Component | Responsibility |
|---|---|
| `app.py` | Streamlit UI entrypoint |
| `graph/workflow.py` | LangGraph definition |
| `agents/` | Individual agent nodes |
| `llm/` | Multi-provider LLM abstraction |
| `mcp_servers/` | MCP server implementations |
| `mcp_client/` | MCP client loading and tool registry |
| `tools/` | Underlying tool logic |
| `memory/` | SQLite persistence layer |
| `schemas/` | Pydantic models and graph state |
| `observability/` | Trace, timings, token logging |
| `tests/` | Unit, integration, and agent tests |

---

## 7. Repository Structure

Create this exact structure:

```text
overthinking-as-a-service/
│
├── app.py
├── README.md
├── requirements.txt
├── .env.example
├── .gitignore
├── pyproject.toml
│
├── agents/
│   ├── __init__.py
│   ├── planner.py
│   ├── emotional.py
│   ├── social_battery.py
│   ├── willingness_to_spend.py
│   ├── future_regret.py
│   ├── existential.py
│   ├── practical_adult.py
│   ├── debate.py
│   ├── reflection.py
│   └── verdict.py
│
├── graph/
│   ├── __init__.py
│   └── workflow.py
│
├── llm/
│   ├── __init__.py
│   ├── provider.py
│   ├── openai_provider.py
│   ├── anthropic_provider.py
│   ├── ollama_provider.py
│   └── datasaur_provider.py
│
├── mcp_client/
│   ├── __init__.py
│   └── client.py
│
├── mcp_servers/
│   ├── __init__.py
│   ├── calendar_server.py
│   ├── weather_server.py
│   └── memory_server.py
│
├── tools/
│   ├── __init__.py
│   ├── google_calendar.py
│   ├── weather.py
│   └── memory_tools.py
│
├── memory/
│   ├── __init__.py
│   ├── database.py
│   ├── models.py
│   └── repository.py
│
├── schemas/
│   ├── __init__.py
│   ├── inputs.py
│   ├── outputs.py
│   └── state.py
│
├── prompts/
│   ├── planner.md
│   ├── emotional.md
│   ├── social_battery.md
│   ├── willingness_to_spend.md
│   ├── future_regret.md
│   ├── existential.md
│   ├── practical_adult.md
│   ├── debate.md
│   ├── reflection.md
│   └── verdict.md
│
├── observability/
│   ├── __init__.py
│   ├── tracer.py
│   └── token_usage.py
│
├── credentials/
│   └── .gitkeep
│
├── data/
│   └── overthinking.db
│
└── tests/
    ├── unit/
    ├── integration/
    └── agent/
```

---

## 8. Configuration

### 8.1 `.env.example`

Create:

```env
APP_ENV=local

# LLM provider: openai | anthropic | ollama | datasaur
LLM_PROVIDER=openai

# Generic OpenAI-compatible config
OPENAI_API_KEY=
OPENAI_BASE_URL=
OPENAI_MODEL=gpt-4.1-mini

# Anthropic config
ANTHROPIC_API_KEY=
ANTHROPIC_MODEL=claude-3-5-sonnet-latest

# Ollama config
OLLAMA_BASE_URL=http://localhost:11434
OLLAMA_MODEL=llama3.1

# Datasaur LLM Labs config
DATASAUR_LLM_BASE_URL=
DATASAUR_LLM_API_KEY=
DATASAUR_LLM_MODEL=

# App config
SQLITE_DB_PATH=data/overthinking.db
DEFAULT_TIMEZONE=Australia/Melbourne
MAX_AGENT_RETRIES=1
MAX_GRAPH_STEPS=20

# Google Calendar
GOOGLE_CALENDAR_CREDENTIALS_PATH=credentials/google_calendar_credentials.json
GOOGLE_CALENDAR_TOKEN_PATH=credentials/google_calendar_token.json

# Weather default
DEFAULT_LATITUDE=-37.8136
DEFAULT_LONGITUDE=144.9631
DEFAULT_CITY=Melbourne
```

### 8.2 `.gitignore`

Create:

```gitignore
.env
.venv/
__pycache__/
*.pyc
credentials/*
!credentials/.gitkeep
data/*.db
.streamlit/secrets.toml
.pytest_cache/
.coverage
htmlcov/
```

---

## 9. Data Model

Use SQLite with SQLAlchemy.

### 9.1 Table: `decisions`

| Field | Type | Notes |
|---|---|---|
| `id` | string UUID | Primary key |
| `created_at` | datetime | Required |
| `updated_at` | datetime | Required |
| `decision_text` | text | Required |
| `context` | text nullable | Optional |
| `energy` | int | 0–10 |
| `stress` | int | 0–10 |
| `social_battery` | int | 0–10 |
| `willingness_to_spend` | int | 0–10 |
| `cost` | float nullable | Optional |
| `current_leaning` | text nullable | Optional |
| `status` | string | draft, analysed, decided, reviewed |
| `final_recommendation` | text nullable | Final answer |
| `confidence_score` | float nullable | 0–100 |
| `regret_score` | float nullable | 0–100 |
| `social_cost_score` | float nullable | 0–100 |
| `brutal_truth` | text nullable | Final punchline |

### 9.2 Table: `agent_runs`

| Field | Type |
|---|---|
| `id` | string UUID |
| `decision_id` | FK |
| `agent_name` | string |
| `started_at` | datetime |
| `completed_at` | datetime nullable |
| `status` | string |
| `input_json` | JSON text |
| `output_json` | JSON text nullable |
| `error` | text nullable |
| `duration_ms` | int nullable |
| `token_input` | int nullable |
| `token_output` | int nullable |

### 9.3 Table: `tool_calls`

| Field | Type |
|---|---|
| `id` | string UUID |
| `decision_id` | FK |
| `tool_name` | string |
| `started_at` | datetime |
| `completed_at` | datetime nullable |
| `input_json` | JSON text |
| `output_json` | JSON text nullable |
| `error` | text nullable |
| `duration_ms` | int nullable |

### 9.4 Table: `decision_outcomes`

| Field | Type |
|---|---|
| `id` | string UUID |
| `decision_id` | FK |
| `created_at` | datetime |
| `final_choice` | text |
| `expected_outcome` | text nullable |
| `actual_outcome` | text nullable |
| `lesson_learned` | text nullable |
| `outcome_rating` | string, good/mixed/poor/unknown |

### 9.5 Table: `memory_patterns`

| Field | Type |
|---|---|
| `id` | string UUID |
| `created_at` | datetime |
| `updated_at` | datetime |
| `pattern_name` | string |
| `pattern_description` | text |
| `evidence_count` | int |
| `confidence` | float |
| `last_seen_decision_id` | FK nullable |

---

## 10. Input Schema

Create `schemas/inputs.py`.

```python
from pydantic import BaseModel, Field
from typing import Optional


class DecisionInput(BaseModel):
    decision_text: str = Field(min_length=3, max_length=1000)
    context: Optional[str] = Field(default=None, max_length=3000)

    energy: int = Field(ge=0, le=10)
    stress: int = Field(ge=0, le=10)
    social_battery: int = Field(ge=0, le=10)
    willingness_to_spend: int = Field(ge=0, le=10)

    cost: Optional[float] = Field(default=None, ge=0)
    current_leaning: Optional[str] = Field(default=None, max_length=500)
```

---

## 11. Graph State Schema

Create `schemas/state.py`.

```python
from typing import Any, Literal, Optional, TypedDict


DecisionCategory = Literal[
    "social",
    "financialish",
    "emotional",
    "productivity",
    "healthish_non_medical",
    "career",
    "existential_nonsense",
    "other",
]


class OverthinkState(TypedDict, total=False):
    decision_id: str

    # User input
    decision_text: str
    context: Optional[str]
    energy: int
    stress: int
    social_battery: int
    willingness_to_spend: int
    cost: Optional[float]
    current_leaning: Optional[str]

    # Planner
    categories: list[DecisionCategory]
    agents_to_run: list[str]
    tools_to_call: list[str]
    planner_rationale: str

    # Tool context
    calendar_context: dict[str, Any]
    weather_context: dict[str, Any]
    memory_context: dict[str, Any]

    # Agent outputs
    emotional_output: dict[str, Any]
    social_battery_output: dict[str, Any]
    willingness_to_spend_output: dict[str, Any]
    future_regret_output: dict[str, Any]
    existential_output: dict[str, Any]
    practical_adult_output: dict[str, Any]

    # Synthesis
    debate_output: dict[str, Any]
    reflection_output: dict[str, Any]
    final_output: dict[str, Any]

    # Observability
    trace: list[dict[str, Any]]
    errors: list[dict[str, Any]]
```

---

## 12. Agent Output Schemas

Create `schemas/outputs.py`.

All agents must return structured JSON and validate with Pydantic.

### 12.1 Base Agent Output

```python
from pydantic import BaseModel, Field
from typing import Literal, Optional


class BaseAgentOutput(BaseModel):
    agent_name: str
    summary: str
    recommendation: Literal["yes", "no", "maybe", "delay", "needs_more_context"]
    confidence: float = Field(ge=0, le=100)
    key_reasons: list[str] = Field(default_factory=list)
    warnings: list[str] = Field(default_factory=list)
    comedic_observation: Optional[str] = None
```

### 12.2 Planner Output

```python
class PlannerOutput(BaseModel):
    categories: list[str]
    agents_to_run: list[str]
    tools_to_call: list[str]
    rationale: str
```

### 12.3 Emotional Agent Output

```python
class EmotionalOutput(BaseAgentOutput):
    detected_emotional_drivers: list[str]
    impulse_score: float = Field(ge=0, le=100)
    avoidance_score: float = Field(ge=0, le=100)
    burnout_signal: float = Field(ge=0, le=100)
```

### 12.4 Social Battery Output

```python
class SocialBatteryOutput(BaseAgentOutput):
    battery_impact: Literal["charging", "neutral", "draining"]
    social_cost_score: float = Field(ge=0, le=100)
    recovery_needed: str
    calendar_adjustment: Optional[str] = None
```

### 12.5 Willingness-to-Spend Output

```python
class WillingnessToSpendOutput(BaseAgentOutput):
    spend_alignment: Literal["low", "medium", "high"]
    cooling_period_recommended: bool
    money_story_detected: Optional[str] = None
```

### 12.6 Future Regret Output

```python
class FutureRegretOutput(BaseAgentOutput):
    regret_if_yes: float = Field(ge=0, le=100)
    regret_if_no: float = Field(ge=0, le=100)
    tomorrow_self_view: str
    one_month_self_view: str
```

### 12.7 Existential Output

```python
class ExistentialOutput(BaseAgentOutput):
    deeper_theme: str
    drama_level: float = Field(ge=0, le=100)
```

### 12.8 Practical Adult Output

```python
class PracticalAdultOutput(BaseAgentOutput):
    simplest_next_action: str
    boring_but_correct_take: str
```

### 12.9 Debate Output

```python
class DebateOutput(BaseModel):
    strongest_argument_for_yes: str
    strongest_argument_for_no: str
    key_disagreement: str
    synthesis: str
    provisional_recommendation: Literal["yes", "no", "maybe", "delay"]
    confidence: float = Field(ge=0, le=100)
```

### 12.10 Reflection Output

```python
class ReflectionOutput(BaseModel):
    critique: str
    weak_evidence: list[str]
    overthinking_detected: bool
    adjusted_confidence: float = Field(ge=0, le=100)
    drama_adjustment: str
```

### 12.11 Final Output

```python
class FinalOutput(BaseModel):
    recommendation: Literal["yes", "no", "maybe", "delay"]
    recommendation_text: str
    confidence_score: float = Field(ge=0, le=100)
    regret_forecast: str
    social_cost_score: float = Field(ge=0, le=100)
    emotional_damage_score: float = Field(ge=0, le=100)
    next_best_action: str
    brutal_truth: str
    agent_summary: list[str]
```

---

## 13. Agent Specifications

### 13.1 Planner Agent

Files:

```text
agents/planner.py
prompts/planner.md
```

#### Responsibility

The Planner Agent decides:

- decision categories
- agents to run
- MCP tools to call

#### Routing Rules

Always run:

- `emotional`
- `future_regret`
- `practical_adult`

Run `social_battery` if:

- decision involves going somewhere
- decision involves other people
- decision involves networking, calls, meetings, or social interaction
- social battery, energy, or stress is relevant

Run `willingness_to_spend` if:

- cost is provided
- query mentions buy, purchase, order, subscribe, rent, upgrade, or booking
- willingness to spend is relevant

Run `existential`:

- Always in V1, because it is core to the product personality

Call `calendar` MCP if:

- decision involves timing, events, schedule, fatigue, workload, meetings, networking, or going out

Call `weather` MCP if:

- decision involves going outside, travel, walking, or weather-sensitive activities

Call `memory` MCP:

- Always retrieve relevant past decisions

#### Required Output

Return `PlannerOutput`.

---

### 13.2 Emotional Agent

#### Role

Analyse emotional drivers behind the decision.

#### Must Detect

- impulse
- avoidance
- burnout
- fear of missing out
- ego justification
- stress reward-seeking
- procrastination

#### Tone

Useful but slightly dramatic.

#### Must Not

- give medical advice
- diagnose mental health conditions
- shame the user

---

### 13.3 Social Battery Agent

#### Role

Assess whether the decision drains or restores social capacity.

#### Inputs

- self-reported social battery
- energy
- stress
- calendar density
- decision context

#### Required Logic

If calendar density is high:

- increase social cost
- lower recommendation for optional social commitments

If social battery <= 3:

- be cautious about optional social events

If energy <= 3 and stress >= 7:

- recommend delay or skip unless upside is clear

---

### 13.4 Willingness-to-Spend Agent

#### Role

Replace a real expense agent.

This agent does **not** access bank data.

It uses:

- user willingness-to-spend score
- optional item cost
- context
- current leaning
- emotional drivers

#### Required Logic

If willingness_to_spend >= 8:

- spending is acceptable only if emotional and practical reasoning align

If willingness_to_spend <= 3:

- recommend delay unless necessity is high

If cost is missing:

- reason qualitatively only

#### Must Not

- pretend to know the user’s finances
- infer bank balance
- access financial accounts

---

### 13.5 Future Regret Agent

#### Role

Simulate how the user may feel later.

#### Required Perspectives

- tomorrow self
- one-month self

#### Output

- regret if yes
- regret if no
- recommendation

---

### 13.6 Existential Agent

#### Role

Provide the comedic “overthinking” flavour.

#### Style

Funny but not useless.

Examples:

```text
This may not be about bubble tea. It may be about the need for a small controllable joy in a chaotic week.
```

```text
The keyboard is not the problem. The belief that a new setup will create a new personality may be the problem.
```

#### Must Not

- become mean
- become too dark
- make clinical claims

---

### 13.7 Practical Adult Agent

#### Role

The grounded counterweight.

#### Style

Simple, calm, mildly boring.

Example:

```text
Eat dinner first. If you still want it in 30 minutes, go.
```

---

### 13.8 Debate Agent

#### Role

Synthesis node.

It receives all previous agent outputs and produces:

- strongest yes argument
- strongest no argument
- key disagreement
- synthesis
- provisional recommendation

---

### 13.9 Reflection Agent

#### Role

Critique the system’s own analysis.

#### Must Check

- Did the agents overreact?
- Was the recommendation based on weak evidence?
- Did the Existential Agent catastrophise?
- Was tool context actually relevant?
- Is confidence too high?

#### Required Behaviour

The Reflection Agent may adjust confidence downward.

---

### 13.10 Final Verdict Agent

#### Role

Create final answer.

#### Required Output Sections

- Recommendation
- Confidence
- Why
- Future Regret Forecast
- Social Cost
- Emotional Damage Score
- Next Best Action
- Brutal Truth
- Agent Notes

---

## 14. LangGraph Workflow

### 14.1 Required Nodes

Implement these nodes:

```text
start
planner
load_memory_context
call_calendar_tool
call_weather_tool
emotional_agent
social_battery_agent
willingness_to_spend_agent
future_regret_agent
existential_agent
practical_adult_agent
debate_agent
reflection_agent
verdict_agent
save_decision
end
```

### 14.2 Workflow Logic

Pseudo-flow:

```text
START
→ planner
→ load_memory_context
→ conditional tool calls
→ conditional specialist agents
→ debate_agent
→ reflection_agent
→ verdict_agent
→ save_decision
→ END
```

### 14.3 Conditional Routing

After planner:

```python
if "calendar" in tools_to_call:
    run calendar tool

if "weather" in tools_to_call:
    run weather tool

always run memory retrieval

for each agent in agents_to_run:
    run the corresponding agent
```

### 14.4 Parallelism

If practical, run independent specialist agents concurrently.

If concurrency adds complexity, keep sequential execution for V1 but structure code so parallel execution can be added later.

### 14.5 Max Graph Steps

Hard cap:

```text
MAX_GRAPH_STEPS=20
```

No infinite loops.

### 14.6 Streaming

Use agent-level streaming, not token-level streaming.

The Streamlit UI should show:

```text
✓ Planner Agent completed
✓ Memory MCP called
✓ Calendar MCP called
✓ Emotional Agent completed
✓ Debate Agent completed
✓ Reflection Agent completed
✓ Final Verdict generated
```

---

## 15. MCP Specification

Use real MCP servers.

### 15.1 MCP Servers

Create three MCP servers:

```text
calendar_server.py
weather_server.py
memory_server.py
```

### 15.2 Calendar MCP

#### Tool: `calendar_density`

Input:

```json
{
  "days": 3
}
```

Output:

```json
{
  "days_checked": 3,
  "event_count": 8,
  "density": "high",
  "early_meetings": true,
  "evening_events": false,
  "summary": "You have a high meeting load over the next 3 days."
}
```

#### Tool: `upcoming_commitments_summary`

Input:

```json
{
  "days": 3
}
```

Output:

```json
{
  "summary": "Tomorrow morning has two meetings. No evening commitments detected.",
  "commitment_pressure": "medium"
}
```

#### Permissions

Use Google Calendar read-only only:

```text
https://www.googleapis.com/auth/calendar.readonly
```

#### Privacy Requirement

Do not expose full event descriptions in final answers unless absolutely necessary.

Prefer summarised calendar context.

---

### 15.3 Weather MCP

Use Open-Meteo or equivalent free no-key provider.

#### Tool: `current_weather`

Input:

```json
{
  "latitude": -37.8136,
  "longitude": 144.9631
}
```

Output:

```json
{
  "temperature_c": 13.2,
  "rain_expected": true,
  "windy": false,
  "summary": "Cold and rainy."
}
```

#### Tool: `weather_decision_context`

Input:

```json
{
  "activity_type": "going_out"
}
```

Output:

```json
{
  "weather_friction": "medium",
  "summary": "Rain increases the friction of going outside."
}
```

---

### 15.4 Memory MCP

#### Tool: `retrieve_similar_decisions`

Input:

```json
{
  "decision_text": "Should I buy another keyboard?"
}
```

Output:

```json
{
  "similar_decisions": [
    {
      "decision_text": "Should I buy a new mouse?",
      "final_recommendation": "delay",
      "outcome_rating": "mixed"
    }
  ],
  "patterns": [
    "The user often considers tech purchases after stressful weeks."
  ]
}
```

#### Tool: `save_memory_pattern`

Input:

```json
{
  "pattern_name": "stress_purchase_rationalisation",
  "pattern_description": "User often frames purchases as productivity upgrades after stressful periods.",
  "confidence": 0.72
}
```

Output:

```json
{
  "saved": true
}
```

---

## 16. LLM Provider Abstraction

### 16.1 Requirement

Implement a provider interface so the app can switch between:

- OpenAI-compatible API
- Anthropic
- Ollama
- Datasaur LLM Labs

### 16.2 Provider Interface

Create `llm/provider.py`.

```python
from abc import ABC, abstractmethod
from typing import Any


class LLMProvider(ABC):
    @abstractmethod
    def generate_json(
        self,
        system_prompt: str,
        user_prompt: str,
        schema: type,
        temperature: float = 0.4,
    ) -> Any:
        pass

    @abstractmethod
    def generate_text(
        self,
        system_prompt: str,
        user_prompt: str,
        temperature: float = 0.5,
    ) -> str:
        pass
```

### 16.3 JSON Validation

Every agent must:

1. call the LLM
2. parse JSON
3. validate with Pydantic
4. retry once if validation fails
5. log failure if retry fails

### 16.4 Datasaur LLM Labs

Implement `datasaur_provider.py` as an OpenAI-compatible provider if the configured endpoint supports that pattern.

Do not hard-code Datasaur-specific assumptions beyond:

```env
DATASAUR_LLM_BASE_URL=
DATASAUR_LLM_API_KEY=
DATASAUR_LLM_MODEL=
```

---

## 17. Streamlit UI Specification

### 17.1 Main Layout

Use a simple layout:

```text
Title: Overthinking-as-a-Service
Subtitle: An unnecessarily sophisticated AI system for tiny life decisions.

Left/Main:
- Decision input form
- Run button
- Final verdict

Right/Sidebar:
- Settings
- LLM provider
- Previous decisions
- Debug mode toggle
```

### 17.2 Input Form

Fields:

- Decision text
- Context
- Energy slider 0–10
- Stress slider 0–10
- Social battery slider 0–10
- Willingness to spend slider 0–10
- Optional cost
- Current leaning

### 17.3 Run Button

Button text:

```text
Overthink this
```

### 17.4 Streaming Trace UI

Show expandable sections:

```text
Agent Trace
- Planner Agent
- Memory MCP
- Calendar MCP
- Weather MCP
- Emotional Agent
- Social Battery Agent
- Future Regret Agent
- Existential Agent
- Practical Adult Agent
- Debate Agent
- Reflection Agent
- Final Verdict
```

Each section should show:

- status
- duration
- summary
- raw JSON if debug mode enabled

### 17.5 Final Verdict UI

Display:

```text
Recommendation: Skip it
Confidence: 81%
Regret Forecast: Low if skipped, moderate if attended
Social Cost: 72/100
Emotional Damage Score: 18/100
Next Best Action: Stay home, drink tea, send one useful LinkedIn message instead.
Brutal Truth: You are not networking, you are trying to outsource hope.
```

### 17.6 Previous Decisions

Sidebar should show recent decisions from SQLite.

Clicking one should load:

- input
- final verdict
- agent traces
- outcome if available

---

## 18. Observability

### 18.1 Required Logs

For every run, log:

- decision ID
- graph start time
- graph end time
- agent start/end time
- tool call start/end time
- error states
- validation failures
- token usage if provider returns it
- final recommendation
- confidence score

### 18.2 Trace Object

Each node should append to `state["trace"]`:

```json
{
  "step": "emotional_agent",
  "status": "completed",
  "duration_ms": 1234,
  "summary": "Detected stress-reward seeking.",
  "timestamp": "2026-05-08T16:00:00+10:00"
}
```

### 18.3 Debug Mode

Streamlit sidebar should have:

```text
Show raw agent JSON
Show tool outputs
Show token usage
```

---

## 19. Error Handling

### 19.1 LLM Failure

If one specialist agent fails:

- record error
- continue graph if non-critical
- final verdict should mention incomplete analysis in debug only

If Planner fails:

- stop workflow
- show error

If Verdict fails:

- stop workflow
- show error

### 19.2 Tool Failure

If Calendar MCP fails:

- continue without calendar context
- add warning to trace

If Weather MCP fails:

- continue without weather context

If Memory MCP fails:

- continue without memory

### 19.3 Validation Failure

Every structured LLM output gets one repair retry.

Repair prompt:

```text
Your previous response failed schema validation.

Return only valid JSON matching this schema:
{schema}

Original invalid response:
{response}
```

---

## 20. Safety and Privacy Requirements

### 20.1 Mandatory Safety Rules

- App is local-first.
- No auth needed.
- No public hosting.
- Google Calendar must be read-only.
- Do not store Google credentials in Git.
- Do not expose arbitrary shell MCP tools.
- Do not expose full calendar descriptions unnecessarily.
- Do not add bank, card, or payment access.
- Do not create, edit, or delete calendar events.

### 20.2 Sensitive Decisions

If user asks about medical, legal, financial, or safety-critical decisions, the app should:

- avoid pretending to be an expert
- recommend professional advice where appropriate
- still provide low-stakes decision framing if safe

Example:

```text
This seems more serious than a tiny overthinking decision. I can help structure your thinking, but this should not replace professional advice.
```

---

## 21. Testing Strategy

### 21.1 Unit Tests

Test:

- input validation
- output schema validation
- planner routing logic
- scoring helpers
- database repository
- memory retrieval
- weather parsing
- calendar density calculation

### 21.2 Integration Tests

Test:

- full graph run with mocked LLM
- graph run with mocked MCP tools
- calendar MCP server tool response
- weather MCP server tool response
- SQLite persistence

### 21.3 Agent Tests

Use deterministic mock LLM responses.

Test:

- each agent returns valid schema
- validation retry works
- debate agent synthesises multiple outputs
- reflection agent adjusts confidence
- final verdict includes all required fields

### 21.4 Smoke Test

Create a CLI or pytest smoke test:

```text
Decision:
Should I buy bubble tea tonight?

Expected:
- graph completes
- final recommendation exists
- confidence score exists
- at least 5 trace steps exist
- decision saved to SQLite
```

---

## 22. Implementation Milestones

### Milestone 1: Project Skeleton

Deliver:

- repo structure
- requirements
- env config
- Streamlit shell
- SQLite setup
- basic README

Acceptance:

```bash
streamlit run app.py
```

opens a working empty app.

---

### Milestone 2: LLM Provider Layer

Deliver:

- provider interface
- OpenAI-compatible provider
- Anthropic provider stub
- Ollama provider stub
- Datasaur provider stub
- JSON validation helper

Acceptance:

- can call `generate_json`
- validates against Pydantic schema
- retries once on invalid JSON

---

### Milestone 3: Core Agents

Deliver:

- planner
- emotional
- social battery
- willingness-to-spend
- future regret
- existential
- practical adult
- debate
- reflection
- verdict

Acceptance:

- each agent can run independently
- each returns valid schema
- tests pass

---

### Milestone 4: LangGraph Workflow

Deliver:

- graph nodes
- conditional routing
- shared state
- agent-level streaming
- trace logging

Acceptance:

- full graph runs end-to-end
- trace visible in Streamlit
- result saved to DB

---

### Milestone 5: MCP Tools

Deliver:

- calendar MCP server
- weather MCP server
- memory MCP server
- MCP client integration

Acceptance:

- MCP tools callable from graph
- calendar tool returns density
- weather tool returns context
- memory tool retrieves similar decisions

---

### Milestone 6: Observability

Deliver:

- agent run logs
- tool call logs
- token usage support
- debug mode in UI

Acceptance:

- every graph run has trace
- failed nodes are visible
- timing displayed

---

### Milestone 7: Testing

Deliver:

- unit tests
- integration tests
- agent tests
- smoke test

Acceptance:

```bash
pytest
```

passes.

---

### Milestone 8: Polish

Deliver:

- README
- architecture diagram
- example screenshots placeholder
- example decisions
- setup instructions
- limitations section

---

## 23. README Requirements

The README must include:

- product description
- why this project exists
- architecture overview
- LangGraph workflow explanation
- MCP tool explanation
- setup instructions
- Google Calendar setup instructions
- environment variables
- how to run tests
- privacy notes
- future improvements

---

## 24. Example Prompt Files

### 24.1 `prompts/existential.md`

```text
You are the Existential Agent for Overthinking-as-a-Service.

Your job is to analyse a tiny decision as if it may reveal a deeper human pattern.

Be funny, insightful, and slightly dramatic, but do not be cruel, clinical, or unsafe.

You must return valid JSON matching the provided schema.

Focus on:
- deeper theme
- emotional symbolism
- possible over-optimisation
- whether the user is outsourcing courage, rest, joy, or avoidance

Do not diagnose mental health conditions.
Do not give medical, legal, or financial advice.
```

### 24.2 `prompts/practical_adult.md`

```text
You are the Practical Adult Agent.

Your job is to provide the boring but probably correct answer.

Be grounded, concise, and useful.

You are the counterweight to the more dramatic agents.

You must return valid JSON matching the provided schema.
```

### 24.3 `prompts/reflection.md`

```text
You are the Reflection Agent.

Your job is to critique the previous agent outputs.

Check:
- Are agents overreacting?
- Is the evidence weak?
- Is confidence too high?
- Did the Existential Agent become too dramatic?
- Were tool results actually relevant?

Return valid JSON only.
```

---

## 25. Coding Standards

### 25.1 General

- Use type hints.
- Use Pydantic for validation.
- Keep agents modular.
- Keep prompts in separate markdown files.
- Do not hard-code API keys.
- Do not put business logic in Streamlit UI.
- Do not return raw unvalidated LLM text.

### 25.2 Agent Node Pattern

Every agent node should follow this pattern:

```python
def emotional_node(state: OverthinkState) -> dict:
    start trace
    build prompt
    call llm.generate_json(...)
    validate output
    persist agent run
    append trace
    return {"emotional_output": output.model_dump()}
```

### 25.3 Tool Node Pattern

Every tool call should:

```python
start timer
call MCP tool
validate/sanitise output
persist tool call
append trace
return partial state update
```

---

## 26. Acceptance Criteria

The project is complete when:

- Streamlit app runs locally.
- User can submit a decision.
- LangGraph workflow executes.
- Planner routes agents conditionally.
- Agent-level streaming appears in UI.
- Google Calendar read-only context works.
- Weather context works.
- Memory retrieval and storage work.
- Debate and reflection nodes run.
- Final verdict is structured and readable.
- All agent outputs are validated.
- SQLite stores decisions and traces.
- Tests pass.
- README explains setup and architecture.

---

## 27. Example Demo Scenarios

Include these as seed/demo examples.

### 27.1 Bubble Tea

```text
Should I buy bubble tea tonight?
Energy: 5
Stress: 8
Social battery: 4
Willingness to spend: 7
```

Expected:

- Emotional Agent detects stress treat.
- Willingness Agent says acceptable but maybe smaller size.
- Practical Adult suggests walk there, no delivery.
- Final verdict likely yes with constraints.

### 27.2 Networking Event

```text
Should I go to this networking event tonight?
Energy: 4
Stress: 7
Social battery: 3
Willingness to spend: 5
```

Expected:

- Calendar tool called.
- Weather tool called.
- Social Battery Agent heavily weighted.
- Final verdict likely skip or go only with clear goal.

### 27.3 Mechanical Keyboard

```text
Should I buy another mechanical keyboard?
Energy: 6
Stress: 6
Social battery: 5
Willingness to spend: 6
Cost: 180
```

Expected:

- Willingness-to-Spend Agent triggered.
- Existential Agent jokes about productivity identity.
- Future Regret Agent recommends cooling period.
- Final verdict likely delay.

---

## 28. Future Enhancements

Do not implement in V1 unless everything above is complete.

Possible later additions:

- local model mode via Ollama
- outcome review reminders
- markdown export
- graph visualisation
- prompt evaluation harness
- voice input
- different personality modes
- Docker setup
- cloud demo mode with mocked tools

---

## 29. Final Build Instruction

Build this as a **serious technical portfolio project wearing a silly costume**.

The app should feel funny, but the implementation should be clean, modular, typed, tested, observable, and safe.

Prioritise:

1. Correct architecture
2. Working end-to-end flow
3. Clear agent trace
4. Real MCP integration
5. Safe local-first data handling
6. Good README

Do not prioritise:

- fancy frontend
- production auth
- SaaS deployment
- unnecessary integrations
- excessive abstractions

Final command must work:

```bash
streamlit run app.py
```
