from pydantic import BaseModel

class DataSchema(BaseModel):
    value: float
    confidence: float = 0.85

    class Config:
        extra = "forbid"  # Prevent extra fields

class ValidationConstraint:
    @staticmethod
    def value_range(value):
        return 0 <= value <= 100
