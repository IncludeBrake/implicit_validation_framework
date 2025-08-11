from core.base_agent import ValidatingAgent

class AgentB(ValidatingAgent):
    def __init__(self, expectation_bus):
        schema = {"value": float}
        constraints = {"value": lambda x: 0 <= x <= 100}
        super().__init__("AgentB", schema, constraints)
        self.expectation_bus = expectation_bus

    def run(self, input_data):
        partials = self.expectation_bus.get_expectations_for("AgentB")
        validation = self.validate(input_data, partials, input_data.get("confidence", 0.5))

        if not validation.success:
            print(f"❌ AgentB rejected input: {validation.reason}")
            return {"status": "invalid", "reason": validation.reason}
        
        print(f"✅ AgentB accepted input.")
        return {"status": "valid", "processed": input_data["value"] * 2}
# Placeholder
