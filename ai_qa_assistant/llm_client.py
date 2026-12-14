import json
import os
import requests

from .prompts import SYSTEM_PROMPT, build_user_prompt

class LLMConfigurationError(RuntimeError):
    pass

class OpenAICompatibleClient:
    """Minimal client for providers exposing POST /chat/completions."""

    def __init__(self, api_key=None, base_url=None, model=None, timeout=60):
        self.api_key = api_key or os.getenv("AI_API_KEY")
        self.base_url = (base_url or os.getenv("AI_BASE_URL", "https://api.openai.com/v1")).rstrip("/")
        self.model = model or os.getenv("AI_MODEL", "gpt-4.1-mini")
        self.timeout = timeout
        if not self.api_key:
            raise LLMConfigurationError("Defina AI_API_KEY no ambiente antes de usar --provider openai.")

    def generate(self, requirement: str) -> dict:
        url = f"{self.base_url}/chat/completions"
        headers = {"Authorization": f"Bearer {self.api_key}", "Content-Type": "application/json"}
        body = {
            "model": self.model,
            "temperature": 0.2,
            "response_format": {"type": "json_object"},
            "messages": [
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": build_user_prompt(requirement)},
            ],
        }
        response = requests.post(url, headers=headers, json=body, timeout=self.timeout)
        response.raise_for_status()
        content = response.json()["choices"][0]["message"]["content"]
        try:
            return json.loads(content)
        except json.JSONDecodeError as exc:
            raise ValueError("O provedor não retornou JSON válido.") from exc
