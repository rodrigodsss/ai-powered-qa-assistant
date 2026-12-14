import argparse
from pathlib import Path

from .generator import TestPlanGenerator
from .render import write_artifacts

def main():
    parser = argparse.ArgumentParser(description="Gera artefatos de QA a partir de um requisito.")
    parser.add_argument("--input", required=True, help="Caminho para arquivo .txt com o requisito.")
    parser.add_argument("--output-dir", default="output", help="Diretório de saída.")
    parser.add_argument("--provider", choices=["mock", "openai"], default="mock")
    args = parser.parse_args()

    requirement_path = Path(args.input)
    if not requirement_path.is_file():
        parser.error(f"Arquivo de entrada não encontrado: {requirement_path}")

    requirement = requirement_path.read_text(encoding="utf-8")
    plan = TestPlanGenerator(provider=args.provider).generate(requirement)
    outputs = write_artifacts(plan, args.output_dir)

    print("Artefatos gerados:")
    for path in outputs:
        print(f"- {path}")

if __name__ == "__main__":
    main()
