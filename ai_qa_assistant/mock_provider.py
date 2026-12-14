def generate_mock(requirement: str) -> dict:
    """Deterministic sample provider; useful for demos and CI, not an AI model."""
    summary = requirement.strip().splitlines()[0][:180] if requirement.strip() else "Requisito não informado"
    return {
        "requirement_summary": summary,
        "assumptions": ["O ambiente de teste está disponível.", "As contas utilizadas são fictícias."],
        "open_questions": [
            "Qual é a política de bloqueio após tentativas inválidas?",
            "Existe limite de tamanho e complexidade para a senha?",
            "Há requisito de MFA ou recuperação de senha?"
        ],
        "risks": [
            "Mensagens de erro podem revelar se uma conta está cadastrada.",
            "Ausência de limitação de tentativas pode permitir ataques de força bruta."
        ],
        "scenarios": [
            {
                "title": "Login realizado com credenciais válidas",
                "given": "que o usuário possui uma conta ativa e credenciais válidas",
                "when": "informa usuário e senha corretos e solicita autenticação",
                "then": "o sistema autentica o usuário e apresenta a área restrita"
            },
            {
                "title": "Login recusado com senha inválida",
                "given": "que o usuário possui uma conta ativa",
                "when": "informa uma senha incorreta",
                "then": "o sistema nega o acesso e apresenta mensagem segura"
            },
            {
                "title": "Validação de campos obrigatórios",
                "given": "que o usuário está na tela de autenticação",
                "when": "envia o formulário sem preencher as credenciais",
                "then": "o sistema informa os campos obrigatórios sem autenticar"
            }
        ],
        "test_cases": [
            {
                "id": "TC-001", "title": "Autenticar com credenciais válidas", "type": "positive",
                "preconditions": ["Conta fictícia ativa."],
                "steps": ["Acessar a tela de login.", "Informar usuário e senha válidos.", "Acionar Entrar."],
                "expected_result": "Acesso concedido e área autenticada exibida.", "priority": "high"
            },
            {
                "id": "TC-002", "title": "Recusar senha inválida", "type": "negative",
                "preconditions": ["Conta fictícia ativa."],
                "steps": ["Acessar a tela de login.", "Informar usuário válido e senha incorreta.", "Acionar Entrar."],
                "expected_result": "Acesso negado, sem exposição de informação sensível.", "priority": "high"
            },
            {
                "id": "TC-003", "title": "Impedir envio de campos vazios", "type": "negative",
                "preconditions": ["Tela de login disponível."],
                "steps": ["Deixar usuário e senha vazios.", "Acionar Entrar."],
                "expected_result": "Validação dos campos obrigatórios; nenhuma sessão é criada.", "priority": "medium"
            }
        ],
        "test_data": [
            {"name": "Usuário válido", "value": "qa.demo@example.test", "purpose": "Fluxo positivo com conta fictícia."},
            {"name": "Senha inválida", "value": "Senha-Ficticia-Errada-123", "purpose": "Validar rejeição de credencial."},
            {"name": "Usuário vazio", "value": "", "purpose": "Validar campo obrigatório."}
        ],
        "automation_suggestions": [
            {"level": "API", "suggestion": "Validar autenticação e resposta para credenciais válidas/inválidas.", "example": "Verificar status HTTP, contrato JSON e criação de sessão sem registrar tokens."},
            {"level": "UI", "suggestion": "Automatizar preenchimento, submissão e mensagens de validação.", "example": "Usar Playwright ou Selenium com seletores estáveis."}
        ]
    }
