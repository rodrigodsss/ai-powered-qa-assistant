from typing import Any

REQUIRED_TOP_LEVEL = {
    "requirement_summary",
    "assumptions",
    "open_questions",
    "risks",
    "scenarios",
    "test_cases",
    "test_data",
    "automation_suggestions",
}

def validate_test_plan(payload: Any) -> dict:
    """Validate the minimum contract expected from the generator."""
    if not isinstance(payload, dict):
        raise ValueError("A resposta precisa ser um objeto JSON.")

    missing = REQUIRED_TOP_LEVEL - payload.keys()
    if missing:
        raise ValueError(f"Campos obrigatórios ausentes: {', '.join(sorted(missing))}")

    for key in ("assumptions", "open_questions", "risks", "scenarios",
                "test_cases", "test_data", "automation_suggestions"):
        if not isinstance(payload[key], list):
            raise ValueError(f"O campo '{key}' precisa ser uma lista.")

    if not isinstance(payload["requirement_summary"], str) or not payload["requirement_summary"].strip():
        raise ValueError("'requirement_summary' precisa ser um texto não vazio.")

    for index, scenario in enumerate(payload["scenarios"]):
        if not isinstance(scenario, dict) or not all(k in scenario for k in ("title", "given", "when", "then")):
            raise ValueError(f"Cenário {index} inválido: esperado title, given, when e then.")

    for index, case in enumerate(payload["test_cases"]):
        expected = {"id", "title", "type", "preconditions", "steps", "expected_result", "priority"}
        if not isinstance(case, dict) or not expected.issubset(case):
            raise ValueError(f"Caso de teste {index} inválido. Campos esperados: {', '.join(sorted(expected))}.")

    return payload
