import pytest
from ai_qa_assistant.mock_provider import generate_mock
from ai_qa_assistant.schema import validate_test_plan

def test_mock_plan_matches_contract():
    plan = generate_mock("Requisito de exemplo")
    assert validate_test_plan(plan) is plan

def test_missing_required_field_fails():
    plan = generate_mock("Requisito de exemplo")
    del plan["scenarios"]
    with pytest.raises(ValueError, match="Campos obrigatórios ausentes"):
        validate_test_plan(plan)

def test_invalid_scenario_fails():
    plan = generate_mock("Requisito de exemplo")
    plan["scenarios"] = [{"title": "Cenário incompleto"}]
    with pytest.raises(ValueError, match="Cenário 0 inválido"):
        validate_test_plan(plan)
