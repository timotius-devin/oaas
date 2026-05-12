import os
from typing import Any

from llm.openai_provider import OpenAIProvider
from llm.provider import LLMProvider


class DatasaurProvider(LLMProvider):
    def __init__(self):
        self.openai_provider = OpenAIProvider()
        base_url = os.getenv("DATASAUR_LLM_BASE_URL", "")
        api_key = os.getenv("DATASAUR_LLM_API_KEY", "")
        model = os.getenv("DATASAUR_LLM_MODEL", "gpt-4.1-mini")
        if base_url:
            self.openai_provider.client.base_url = base_url
        if api_key:
            self.openai_provider.client.api_key = api_key
        if model:
            self.openai_provider.model = model

    def generate_text(self, system_prompt: str, user_prompt: str, temperature: float = 0.5) -> tuple[str, int, int]:
        return self.openai_provider.generate_text(system_prompt, user_prompt, temperature)

    def generate_json(
        self,
        system_prompt: str,
        user_prompt: str,
        schema: type,
        temperature: float = 0.4,
    ) -> tuple[Any, int, int]:
        return self.openai_provider.generate_json(system_prompt, user_prompt, schema, temperature)
