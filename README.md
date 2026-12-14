# AI-Powered QA Assistant

Assistente de QA que transforma requisitos em artefatos de teste estruturados usando um LLM compatível com a API da OpenAI — ou um modo `mock` para execução local sem chave/API.

O projeto foi pensado como demonstração de **IA aplicada ao ciclo de QA**, com revisão humana obrigatória. Ele não executa testes gerados automaticamente nem considera a saída da IA como verdade: o QA deve revisar requisitos, regras de negócio, cenários e dados antes de utilizá-los.

## O que demonstra

- Análise estruturada de requisitos.
- Geração assistida de cenários BDD/Gherkin.
- Criação de casos de teste positivos, negativos e de borda.
- Sugestão de massas de dados sintéticas.
- Sugestão de testes de API e scripts Python/pytest.
- Saída em JSON e arquivo `.feature`.
- Validação de estrutura e testes automatizados.
- Integração contínua com GitHub Actions.
- Integração opcional com endpoint de LLM compatível com OpenAI.

## Arquitetura

```text
Requisito (.txt)
      |
      v
CLI (Python)
      |
      +---- modo mock (sem credenciais)
      |
      +---- LLM Gateway (API compatível com OpenAI)
      |
      v
Validação da resposta JSON
      |
      +---- test_plan.json
      +---- scenarios.feature
      +---- review_checklist.md
```

## Requisitos

- Python 3.10+
- Para modo real: endpoint e credenciais de um provedor compatível com a API de Chat Completions.

## Executar localmente

```bash
# 1. Clone o repositório
git clone https://github.com/SEU-USUARIO/ai-powered-qa-assistant.git
cd ai-powered-qa-assistant

# 2. Crie e ative um ambiente virtual
python -m venv .venv

# Windows PowerShell
.venv\Scripts\Activate.ps1

# Linux/macOS
source .venv/bin/activate

# 3. Instale dependências
pip install -r requirements.txt

# 4. Gere artefatos usando o modo mock (não precisa de API key)
python -m ai_qa_assistant.cli --input examples/requisito_login.txt --output-dir output --provider mock

# 5. Execute os testes
pytest -q
```

Os arquivos gerados estarão em `output/`.

## Usar um LLM real

O projeto usa variáveis de ambiente para não armazenar segredos no código.

Exemplo para um endpoint compatível com OpenAI:

```bash
# Linux/macOS
export AI_API_KEY="sua-chave"
export AI_BASE_URL="https://api.openai.com/v1"
export AI_MODEL="gpt-4.1-mini"

# Windows PowerShell
$env:AI_API_KEY="sua-chave"
$env:AI_BASE_URL="https://api.openai.com/v1"
$env:AI_MODEL="gpt-4.1-mini"

python -m ai_qa_assistant.cli \
  --input examples/requisito_login.txt \
  --output-dir output \
  --provider openai
```

O endpoint deve implementar `POST /chat/completions` e aceitar `messages`, `model` e `response_format` quando suportado. Se o provedor não suportar `response_format`, ajuste `ai_qa_assistant/llm_client.py` para o contrato dele.

**Atenção:** chamadas a provedores externos podem gerar custos e enviar o requisito para terceiros. Utilize apenas dados fictícios ou autorizados. Nunca envie credenciais, dados pessoais, tokens, informações de clientes ou código confidencial.

## Exemplo de entrada

Veja `examples/requisito_login.txt`.

## Artefatos gerados

- `test_plan.json`: resumo do requisito, riscos, cenários, casos de teste, dados sintéticos e sugestões de automação.
- `scenarios.feature`: cenários BDD em Gherkin.
- `review_checklist.md`: checklist para revisão humana antes de aprovar os artefatos.

## Exemplo de saída

No modo `mock`, o projeto gera uma saída determinística de demonstração. Ela valida o fluxo técnico, mas **não representa análise semântica real por IA**. Para demonstrar geração com IA, configure um provedor real e compare a saída com a revisão de um QA.

## Decisões de qualidade e limitações

1. **Human-in-the-loop:** toda saída exige revisão de QA.
2. **Dados sintéticos:** exemplos não devem conter dados reais.
3. **Não inventa critérios como fatos:** lacunas são sinalizadas como perguntas em aberto.
4. **Sem execução automática de código gerado:** scripts são sugestões para revisão.
5. **Validação de contrato:** a resposta precisa seguir o schema esperado.
6. **Segurança:** segredos são lidos do ambiente; não são gravados nos artefatos.

## Estrutura

```text
ai-powered-qa-assistant/
├── ai_qa_assistant/
│   ├── __init__.py
│   ├── cli.py
│   ├── generator.py
│   ├── llm_client.py
│   ├── mock_provider.py
│   ├── prompts.py
│   ├── render.py
│   └── schema.py
├── examples/
│   └── requisito_login.txt
├── tests/
│   ├── test_generator.py
│   ├── test_render.py
│   └── test_schema.py
├── .github/workflows/ci.yml
├── .gitignore
├── LICENSE
└── requirements.txt
```

## Roadmap

- [ ] Adicionar integração com Azure OpenAI.
- [ ] Publicar métricas de cobertura de requisitos e tempo de elaboração (com baseline real).
- [ ] Integrar execução de testes de API com pytest + requests.
- [ ] Integrar resultados do Azure DevOps Test Plans.
- [ ] Adicionar avaliação automática de consistência e rastreabilidade requisito-cenário.
- [ ] Adicionar testes de segurança para prompt injection e vazamento de dados.

## Como apresentar em entrevista

> Desenvolvi um assistente de QA com Python para demonstrar como IA generativa pode apoiar a análise de requisitos e a criação de artefatos de teste. A solução gera cenários BDD, casos positivos e negativos, dados sintéticos e sugestões de automação. Também implementei validação do formato de saída, modo mock para testes reproduzíveis, testes automatizados e CI no GitHub Actions. A proposta mantém revisão humana antes de qualquer uso dos artefatos.

A descrição acima representa as funcionalidades deste repositório; não afirma experiência profissional com Azure OpenAI ou implantação corporativa.
