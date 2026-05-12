import json
import os
import re
from typing import Any

import ollama
from pydantic import BaseModel

from llm.provider import LLMProvider


class OllamaProvider(LLMProvider):
    def __init__(self):
        self.base_url = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434")
        self.model = os.getenv("OLLAMA_MODEL", "llama3.1")
        self.client = ollama.Client(host=self.base_url)

    def generate_text(self, system_prompt: str, user_prompt: str, temperature: float = 0.5) -> tuple[str, int, int]:
        response = self.client.chat(
            model=self.model,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt},
            ],
            options={"temperature": temperature},
        )
        input_tokens = response.get("prompt_eval_count", 0)
        output_tokens = response.get("eval_count", 0)
        return response["message"]["content"] or "", input_tokens, output_tokens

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
