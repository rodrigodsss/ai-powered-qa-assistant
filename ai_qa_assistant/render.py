import json
from pathlib import Path

def write_artifacts(plan: dict, output_dir: str) -> list[Path]:
    destination = Path(output_dir)
    destination.mkdir(parents=True, exist_ok=True)

    json_path = destination / "test_plan.json"
    json_path.write_text(json.dumps(plan, ensure_ascii=False, indent=2), encoding="utf-8")

    feature_path = destination / "scenarios.feature"
    feature_path.write_text(render_feature(plan), encoding="utf-8")

    checklist_path = destination / "review_checklist.md"
    checklist_path.write_text(render_checklist(plan), encoding="utf-8")

    return [json_path, feature_path, checklist_path]

def render_feature(plan: dict) -> str:
    lines = ["# Gerado com apoio de IA. Revisão humana obrigatória.", "Feature: " + plan["requirement_summary"], ""]
    for scenario in plan["scenarios"]:
        lines.extend([
            "  Scenario: " + scenario["title"],
            "    Given " + scenario["given"],
            "    When " + scenario["when"],
            "    Then " + scenario["then"],
            ""
        ])
    return "\n".join(lines)

def render_checklist(plan: dict) -> str:
    lines = [
        "# Checklist de revisão de QA",
        "",
        "> Revisão humana obrigatória: não aprove artefatos gerados por IA sem validar regras de negócio, segurança e rastreabilidade.",
        "",
        "## Revisão",
        "- [ ] Confirmar que o resumo representa o requisito original.",
        "- [ ] Validar premissas com Product Owner/analista responsável.",
        "- [ ] Resolver ou documentar perguntas em aberto.",
        "- [ ] Confirmar cenários positivos, negativos e de limite aplicáveis.",
        "- [ ] Verificar se resultados esperados estão explícitos e testáveis.",
        "- [ ] Validar dados sintéticos e remover qualquer dado sensível.",
        "- [ ] Revisar sugestões de automação antes de implementar.",
        "- [ ] Confirmar rastreabilidade entre requisito, cenário e caso de teste.",
        "",
        "## Perguntas em aberto identificadas",
    ]
    lines.extend([f"- {item}" for item in plan["open_questions"]] or ["- Nenhuma pergunta registrada."])
    lines.extend(["", "## Riscos identificados"])
    lines.extend([f"- {item}" for item in plan["risks"]] or ["- Nenhum risco registrado."])
    lines.append("")
    return "\n".join(lines)
