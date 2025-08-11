from orchestrator.graph import create_graph
from core.expectation_bus import ExpectationBus
from agents.agent_a import AgentA
from agents.agent_b import AgentB
from agents.reconciliation_agent import ReconciliationAgent

def run_demo():
    bus = ExpectationBus()
    agent_a = AgentA(bus)
    agent_b = AgentB(bus)
    recon_agent = ReconciliationAgent(bus)

    graph = create_graph()
    result = graph.invoke({})
    print("🎯 Demo completed with result:", result)

if __name__ == "__main__":
    run_demo()
