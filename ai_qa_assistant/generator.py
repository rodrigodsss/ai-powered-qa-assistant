from .mock_provider import generate_mock
from .schema import validate_test_plan

class TestPlanGenerator:
    __test__ = False  # Prevent pytest from treating this utility class as a test case.
    def __init__(self, provider="mock"):
        self.provider = provider

    def generate(self, requirement: str) -> dict:
        if not requirement or not requirement.strip():
            raise ValueError("O requisito não pode estar vazio.")

        if self.provider == "mock":
            result = generate_mock(requirement)
        elif self.provider == "openai":
            from .llm_client import OpenAICompatibleClient
            result = OpenAICompatibleClient().generate(requirement)
        else:
            raise ValueError(f"Provedor desconhecido: {self.provider}")

        return validate_test_plan(result)
