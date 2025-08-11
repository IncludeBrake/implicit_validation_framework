class ExpectationBus:
    def __init__(self):
        self.expectations = {}

    def publish_expectations(self, agent_name, expectations: dict):
        if not agent_name or not expectations:
            raise ValueError("Agent name and expectations must not be empty")
        self.expectations[agent_name] = expectations

    def get_expectations_for(self, agent_name):
        return self.expectations.get(agent_name, {})

    def clear_expectations(self, agent_name):
        if agent_name in self.expectations:
            del self.expectations[agent_name]