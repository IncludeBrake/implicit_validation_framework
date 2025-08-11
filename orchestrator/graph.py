from langgraph.graph import StateGraph
from agents.agent_a import AgentA
from agents.agent_b import AgentB
from core.expectation_bus import ExpectationBus
from agents.reconciliation_agent import ReconciliationAgent
from typing import TypedDict, Optional, Any

class AgentState(TypedDict, total=False):
    agent_a_output: dict
    agent_b_result: dict
    reconciliation_input: dict
    retry: bool

def create_graph():
    bus = ExpectationBus()
    agent_a = AgentA(bus)
    agent_b = AgentB(bus)
    recon_agent = ReconciliationAgent(bus)

    def step_a(state):
        # No input required for AgentA
        output = agent_a.run()
        return {"agent_a_output": output}

    def step_b(state):
        agent_a_output = state.get("agent_a_output")
        if not agent_a_output:
            return {"agent_b_result": {"status": "invalid", "reason": "Missing agent_a_output"}}
        result = agent_b.run(agent_a_output)
        if result.get("status") == "invalid":
            return {"reconciliation_input": result}
        return {"agent_b_result": result}

    def step_reconciliation(state):
        reconciliation_input = state.get("reconciliation_input")
        if not reconciliation_input:
            return {"agent_b_result": {"status": "failed", "reason": "Missing reconciliation_input"}}
        result = recon_agent.run(reconciliation_input)
        if result.get("status") != "failed":
            return {"agent_a_output": result, "retry": True}
        return {"agent_b_result": result}

    builder = StateGraph(AgentState)
    builder.add_node("AgentA", step_a)
    builder.add_node("AgentB", step_b)
    builder.add_node("Reconciliation", step_reconciliation)

    builder.set_entry_point("AgentA")
    builder.add_edge("AgentA", "AgentB")
    builder.add_conditional_edges(
        "AgentB",
        lambda state: "Reconciliation" if "reconciliation_input" in state else "END"
    )
    builder.add_edge("Reconciliation", "AgentA")

    return builder.compile()