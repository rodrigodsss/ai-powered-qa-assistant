from ai_qa_assistant.mock_provider import generate_mock
from ai_qa_assistant.render import render_feature, render_checklist, write_artifacts

def test_feature_contains_scenarios():
    plan = generate_mock("Login")
    feature = render_feature(plan)
    assert "Feature:" in feature
    assert "Scenario:" in feature
    assert "Given " in feature

def test_checklist_mentions_human_review():
    checklist = render_checklist(generate_mock("Login"))
    assert "Revisão humana" in checklist
    assert "- [ ]" in checklist

def test_artifacts_are_written(tmp_path):
    paths = write_artifacts(generate_mock("Login"), str(tmp_path))
    assert len(paths) == 3
    assert all(path.exists() for path in paths)
