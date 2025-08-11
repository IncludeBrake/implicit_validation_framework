class ValidationResult:
    def __init__(self, success: bool, reason: str = "", details: dict = None):
        self.success = success
        self.reason = reason
        self.details = details or {}

class ValidatingAgent:
    def __init__(self, name, schema, constraints, confidence_threshold=0.85):
        self.name = name
        self.schema = schema
        self.constraints = constraints
        self.confidence_threshold = confidence_threshold

    def validate(self, input_data, partial_expectations, confidence):
        if confidence < self.confidence_threshold:
            return ValidationResult(False, reason="Low confidence", details={"confidence": confidence})

        for key, expected_type in self.schema.items():
            if key not in input_data or not isinstance(input_data[key], expected_type):
                return ValidationResult(False, reason=f"Schema mismatch on {key}")

        for key, rule in self.constraints.items():
            if key in input_data and not rule(input_data[key]):
                return ValidationResult(False, reason=f"Constraint failed for {key}")

        for key, expected_range in partial_expectations.items():
            if key in input_data and not (expected_range[0] <= input_data[key] <= expected_range[1]):
                return ValidationResult(False, reason=f"Out of expected range: {key}")

        return ValidationResult(True)
