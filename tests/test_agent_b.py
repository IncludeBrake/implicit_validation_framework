import pytest
from core.expectation_bus import ExpectationBus
from agents.agent_b import AgentB

def test_agent_b_validation_pass():
    bus = ExpectationBus()
    bus.publish_expectations("AgentB", {"value": (10.0, 60.0)})
    agent_b = AgentB(bus)

    input_data = {"value": 50.0, "confidence": 0.9}
    result = agent_b.run(input_data)

    assert result["status"] == "valid"

def test_agent_b_validation_fail_low_confidence():
    bus = ExpectationBus()
    bus.publish_expectations("AgentB", {"value": (10.0, 60.0)})
    agent_b = AgentB(bus)

    input_data = {"value": 50.0, "confidence": 0.5}
    result = agent_b.run(input_data)

    assert result["status"] == "invalid"
    assert "Low confidence" in result["reason"]
