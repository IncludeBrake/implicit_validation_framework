class AgentA:
    def __init__(self, expectation_bus):
        self.name = "AgentA"
        self.expectation_bus = expectation_bus
        self.expectation_bus.publish_expectations(self.name, {"value": [0, 50]})

    def run(self):
        # Simulate raw data generation
        raw_data = {"value": 25.0, "confidence": 0.9}
        return raw_data
