import pytest
from ai_qa_assistant.generator import TestPlanGenerator

def test_mock_provider_generates_plan():
    plan = TestPlanGenerator("mock").generate("O sistema permite login.")
    assert plan["requirement_summary"]
    assert len(plan["test_cases"]) >= 1

def test_empty_requirement_is_rejected():
    with pytest.raises(ValueError, match="não pode estar vazio"):
        TestPlanGenerator().generate("   ")

def test_unknown_provider_is_rejected():
    with pytest.raises(ValueError, match="desconhecido"):
        TestPlanGenerator("unknown").generate("Requisito")
