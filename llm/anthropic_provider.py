import json
import os
import re
from typing import Any

from anthropic import Anthropic
from pydantic import BaseModel

from llm.provider import LLMProvider


class AnthropicProvider(LLMProvider):
    def __init__(self):
        self.client = Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))
        self.model = os.getenv("ANTHROPIC_MODEL", "claude-3-5-sonnet-latest")

    def generate_text(self, system_prompt: str, user_prompt: str, temperature: float = 0.5) -> tuple[str, int, int]:
        response = self.client.messages.create(
            model=self.model,
            system=system_prompt,
            messages=[{"role": "user", "content": user_prompt}],
            temperature=temperature,
            max_tokens=4096,
        )
        input_tokens = response.usage.input_tokens if response.usage else 0
        output_tokens = response.usage.output_tokens if response.usage else 0
        content = response.content
        if content and isinstance(content, list):
            return content[0].text, input_tokens, output_tokens
        return "", input_tokens, output_tokens

    def generate_json(
        self,
        system_prompt: str,
        user_prompt: str,
        schema: type,
        temperature: float = 0.4,
    ) -> tuple[Any, int, int]:
        from llm.openai_provider import _extract_json

        full_user_prompt = f"{user_prompt}\n\nReturn only valid JSON. Do not wrap in markdown code blocks."
        total_input = 0
        total_output = 0

        for attempt in range(2):
            try:
                raw, in_tok, out_tok = self.generate_text(system_prompt, full_user_prompt, temperature)
                total_input += in_tok
                total_output += out_tok
                parsed = _extract_json(raw)
                validated = schema(**parsed)
                return validated, total_input, total_output
            except Exception as e:
                if attempt < 1:
                    full_user_prompt = (
                        f"Your previous response failed schema validation.\n\n"
                        f"Error: {e}\n\n"
                        f"Return only valid JSON matching this schema.\n"
                        f"Do not wrap in markdown code blocks.\n\n"
                        f"Original prompt: {user_prompt}"
                    )
                else:
                    raise
