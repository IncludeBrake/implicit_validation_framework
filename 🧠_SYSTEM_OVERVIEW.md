Agent A (raw data) ─────┐
                        │
              [ publishes partial expectations ]
                        ▼
                Expectation Bus
                        │
                        ▼
Agent B (validator/transformer) <─── Validates schema, constraints, expectations

# Self-Correcting Agent Symphony

![Flow Diagram Placeholder]

## Core Concepts

1. Agents validate inputs before use.
2. Expectations are shared upstream.
3. No central validator.
4. Reusable schema + constraints.

1. Agents Don’t Just Pass Data → They Judge It
Each agent has built-in rules about what “good input” looks like. If the input isn’t right, it flags it, notifies the system, and asks for a retry or fallback.

2. No Central Judge Exists → The System Judges Itself
There’s no validator bot. Every agent checks its own input before doing any work. If anything’s wrong, it reports it clearly.

3. Expectations Are Shared Before the Actual Output Arrives
Agents publish what they expect to see (like "value should be between 10 and 20") to a shared “Expectation Bus.” That helps downstream agents know what’s realistic before they even get the real data.

4. All Validation Logic is Reusable Across Agents
Every agent extends from a ValidatingAgent class. You never rewrite validation—just define your schema and constraints.