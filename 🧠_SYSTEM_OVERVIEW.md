flowchart TD
    subgraph Conversation["Conversation Summary"]
        A[Concept: Self-Correcting Symphony] --> B[3 Validation Models]
        B --> C[Chose Expectation-Driven First]
        C --> D[LangGraph + CrewAI Scaffold]
        D --> E[Repo Built + Tests + CI Plan]
    end

    subgraph Repo["Repo Structure"]
        CORE[core/] --> BASE[base_agent.py]
        CORE --> BUS[expectation_bus.py]
        CORE --> SCHEMA[schema_contracts.py]

        AGENTS[agents/] --> A1[agent_a.py]
        AGENTS --> A2[agent_b.py]
        AGENTS --> A3[reconciliation_agent.py]

        ORCH[orchestrator/] --> G1[graph.py]
        ORCH --> G2[agent_sequence.md]
        ORCH --> G3[crewai_roles.py]

        DEMO[demo/] --> D1[run_demo.py]
        TESTS[tests/] --> T1[test_agent_b.py]
    end

    Conversation --> Repo
