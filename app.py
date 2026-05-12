import streamlit as st
from dotenv import load_dotenv

from graph.workflow import create_graph, MAX_GRAPH_STEPS
from memory.database import SessionLocal, init_db
from memory.repository import create_decision, get_recent_decisions, get_decision
from schemas.inputs import DecisionInput
from schemas.state import OverthinkState

from observability.cost import calculate_cost, format_cost

load_dotenv()

st.set_page_config(
    page_title="Overthinking-as-a-Service",
    page_icon="🤔",
    layout="wide",
)

init_db()

# --- Sidebar ---
with st.sidebar:
    st.title("Settings")
    llm_provider = st.selectbox(
        "LLM Provider",
        ["openai", "anthropic", "ollama", "datasaur"],
        index=0,
    )
    debug_mode = st.toggle("Debug mode", value=False)
    st.divider()

    st.subheader("Previous Decisions")
    db = SessionLocal()
    try:
        decisions = get_recent_decisions(db, limit=10)
        for d in decisions:
            label = d.decision_text[:60]
            if len(d.decision_text) > 60:
                label += "..."
            with st.expander(label, expanded=False):
                st.caption(f"Status: {d.status}")
                if d.final_recommendation:
                    st.write(f"Recommendation: **{d.final_recommendation}**")
                if d.confidence_score:
                    st.metric("Confidence", f"{d.confidence_score:.0f}%")
                if d.brutal_truth:
                    st.caption(f"_{d.brutal_truth}_")
    finally:
        db.close()

# --- Main ---
st.title("Overthinking-as-a-Service")
st.caption("An unnecessarily sophisticated AI system for tiny life decisions.")

with st.form("decision_form"):
    col1, col2 = st.columns(2)

    with col1:
        decision_text = st.text_area(
            "Decision",
            placeholder="Should I buy bubble tea tonight?",
            height=100,
        )
        context = st.text_area(
            "Context (optional)",
            placeholder="It might be useful, but I'm tired.",
            height=80,
        )

    with col2:
        energy = st.slider("Energy", 0, 10, 5)
        stress = st.slider("Stress", 0, 10, 5)
        social_battery = st.slider("Social battery", 0, 10, 5)
        willingness_to_spend = st.slider("Willingness to spend", 0, 10, 5)

    cost = st.number_input("Cost (optional, $)", min_value=0.0, step=1.0, value=None, placeholder="$")
    current_leaning = st.text_input("Current leaning (optional)", placeholder="Probably no")

    submitted = st.form_submit_button("Overthink this", type="primary", use_container_width=True)


def run_workflow(input_data: DecisionInput):
    db = SessionLocal()
    try:
        decision = create_decision(db, input_data.model_dump())
        decision_id = decision.id
    finally:
        db.close()

    initial_state: OverthinkState = {
        "decision_id": decision_id,
        "llm_provider": llm_provider,
        "decision_text": input_data.decision_text,
        "context": input_data.context,
        "energy": input_data.energy,
        "stress": input_data.stress,
        "social_battery": input_data.social_battery,
        "willingness_to_spend": input_data.willingness_to_spend,
        "cost": input_data.cost,
        "current_leaning": input_data.current_leaning,
        "trace": [],
        "errors": [],
    }

    trace_container = st.empty()
    result_container = st.empty()
    tools_row = st.empty()

    graph = create_graph()

    PROGRESS_STEPS = ["ensure_decision_id", "planner", "call_tools", "load_memory_context", "agents", "debate_agent", "reflection_agent", "verdict_agent", "save_decision"]
    progress_bar = st.progress(0, text="Starting...")

    try:
        with st.spinner("Overanalysing your tiny decision..."):
            final_state: dict = {}
            agent_costs: list[dict] = []

            for event in graph.stream(initial_state, config={"recursion_limit": MAX_GRAPH_STEPS, "configurable": {"thread_id": str(decision_id)}}, stream_mode="values"):
                final_state = event
                trace = event.get("trace", [])
                errors = event.get("errors", [])

                agents = [e for e in trace if not e.get("step", "").startswith(("calendar_tool", "weather_tool", "memory_tool", "save_decision", "ensure_decision_id"))]
                tools = [e for e in trace if e.get("step", "").startswith(("calendar_tool", "weather_tool", "memory_tool"))]

                with trace_container.container():
                    st.subheader("Agent Trace")

                    if not agents:
                        st.caption("Planning...")
                    for entry in agents:
                        _render_agent_expander(entry, agent_costs, debug_mode)

                if tools:
                    with tools_row.container():
                        _render_tools_bar(tools)

                node_names = [e.get("step", "") for e in trace]
                done = sum(1 for n in PROGRESS_STEPS if any(n in s for s in node_names))
                if agents and agents[-1].get("status") == "completed":
                    current_label = agents[-1].get("step", "analysing")
                else:
                    current_label = "analysing"
                progress_bar.progress(min(done / len(PROGRESS_STEPS), 1.0), text=f"{current_label}")

        if not final_state:
            st.error("Graph returned no output.")
            return

    except Exception as e:
        st.error(f"Workflow failed: {e}")
        return

    progress_bar.empty()

    final_output = final_state.get("final_output", {})
    errors = final_state.get("errors", [])
    trace = final_state.get("trace", [])

    total_cost = sum(c["cost"] for c in agent_costs)
    total_tokens = sum(c["token_input"] + c["token_output"] for c in agent_costs)

    with result_container.container():
        if final_output:
            st.divider()
            st.header("Final Verdict")

            recommendation = final_output.get("recommendation", "maybe")
            rec_text = final_output.get("recommendation_text", "")
            confidence = final_output.get("confidence_score", 0)
            regret = final_output.get("regret_forecast", "")
            social = final_output.get("social_cost_score", 0)
            emotional_damage = final_output.get("emotional_damage_score", 0)
            next_action = final_output.get("next_best_action", "")
            brutal_truth = final_output.get("brutal_truth", "")

            rec_emoji = {"yes": "✅", "no": "❌", "maybe": "🤷", "delay": "⏰"}.get(recommendation, "🤔")

            st.metric(label="Recommendation", value=f"{rec_emoji} {recommendation.upper()}")
            st.write(rec_text)

            col_a, col_b, col_c, col_d = st.columns(4)
            with col_a:
                st.metric("Confidence", f"{confidence:.0f}%")
            with col_b:
                st.metric("Social Cost", f"{social:.0f}/100")
            with col_c:
                st.metric("Emotional Damage", f"{emotional_damage:.0f}/100")
            with col_d:
                st.metric("Cost", format_cost(total_cost))

            st.metric("Tokens", f"{total_tokens:,} (in: {sum(c['token_input'] for c in agent_costs):,} · out: {sum(c['token_output'] for c in agent_costs):,})")

            st.caption(f"_\"{brutal_truth}\"_")

            with st.expander("Regret Forecast"):
                st.write(regret)

            if next_action:
                st.info(f"**Next Best Action:** {next_action}")

            if agent_costs:
                with st.expander("Cost Breakdown"):
                    for ac in agent_costs:
                        st.write(f"**{ac['agent']}**: {format_cost(ac['cost'])} — {ac['token_input']:,} in / {ac['token_output']:,} out ({ac['model']})")

            if debug_mode:
                with st.expander("Raw Final Output"):
                    st.json(final_output)

            with st.expander("Full Trace JSON"):
                st.json(trace)

            if errors:
                with st.expander("Errors"):
                    st.json(errors)
        else:
            st.warning("No final verdict generated.")
            if errors:
                st.error(f"Errors: {errors}")


def _render_agent_expander(entry: dict, agent_costs: list, debug_mode: bool):
    status = entry.get("status", "running")
    name = entry.get("step", "unknown")
    duration = entry.get("duration_ms", 0)
    error_msg = entry.get("error")
    token_in = entry.get("token_input", 0)
    token_out = entry.get("token_output", 0)
    model = entry.get("model", "unknown")
    cost = calculate_cost(token_in, token_out, model)

    if status not in ("running",):
        existing = next((c for c in agent_costs if c["agent"] == name), None)
        if not existing:
            agent_costs.append({"agent": name, "cost": cost, "token_input": token_in, "token_output": token_out, "model": model})

    icon = "✅" if status == "completed" else "❌" if status == "failed" else "⏳"
    dur_s = f"{duration / 1000:.1f}s" if duration else ""
    cost_s = format_cost(cost) if cost > 0 else ""
    extra = " · ".join(filter(None, [dur_s, cost_s]))
    label = f"{icon} {name}"
    if extra:
        label += f" — {extra}"

    with st.expander(label, expanded=status == "failed"):
        if error_msg:
            st.error(error_msg)
        output = entry.get("output", {})
        if output:
            summary = output.get("summary") or output.get("rationale") or output.get("synthesis") or output.get("critique") or output.get("recommendation_text") or output.get("simplest_next_action")
            if summary:
                st.write(f"_{summary}_")
        if token_in or token_out:
            st.caption(f"Tokens: {token_in:,} in · {token_out:,} out  |  Model: {model}")
        if debug_mode:
            st.json(entry)


def _render_tools_bar(tools: list):
    parts = []
    for t in tools:
        status = t.get("status", "running")
        icon = "✅" if status == "completed" else "❌"
        dur = f"{t.get('duration_ms', 0)}ms" if t.get("duration_ms") else ""
        parts.append(f"{icon} {t.get('step', 'tool')} {dur}".strip())
    st.caption(" · ".join(parts))


if submitted:
    if not decision_text or len(decision_text.strip()) < 3:
        st.error("Decision text must be at least 3 characters.")
    else:
        try:
            input_data = DecisionInput(
                decision_text=decision_text.strip(),
                context=context.strip() if context else None,
                energy=energy,
                stress=stress,
                social_battery=social_battery,
                willingness_to_spend=willingness_to_spend,
                cost=cost if cost else None,
                current_leaning=current_leaning.strip() if current_leaning else None,
            )
        except Exception as e:
            st.error(f"Invalid input: {e}")
        else:
            run_workflow(input_data)
