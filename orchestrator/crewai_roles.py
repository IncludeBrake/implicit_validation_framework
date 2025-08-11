from crewai import Agent

def make_agents():
    return [
        Agent(name="AgentA", role="data-generator", goal="Produce sample numeric data"),
        Agent(name="AgentB", role="validator", goal="Verify and transform input if valid")
    ]

