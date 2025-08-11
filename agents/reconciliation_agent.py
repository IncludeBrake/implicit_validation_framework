from core.base_agent import ValidatingAgent

class ReconciliationAgent(ValidatingAgent):
    def __init__(self, expectation_bus):
        schema = {"status": str, "reason": str}
        constraints = {"status": lambda x: x in ["valid", "invalid"]}
        super().__init__("ReconciliationAgent", schema, constraints)
        self.expectation_bus = expectation_bus

    def run(self, input_data):
        if input_data.get("status") == "invalid":
            print(f"🔄 Reconciliation triggered: {input_data['reason']}")
            # Simulate correction: adjust value within expected range
            corrected_data = {"value": 10, "confidence": 0.95}
            validation = self.validate(corrected_data, self.expectation_bus.get_expectations_for("AgentB"), corrected_data["confidence"])
            if validation.success:
                print("✅ Reconciliation succeeded with corrected data.")
                return corrected_data
            else:
                print("❌ Reconciliation failed.")
                return {"status": "failed", "reason": validation.reason}
        return input_data
