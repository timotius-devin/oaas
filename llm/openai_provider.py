import json
import os
import re
from typing import Any

import openai
from pydantic import BaseModel

from llm.provider import LLMProvider


class OpenAIProvider(LLMProvider):
    def __init__(self):
        self.client = openai.OpenAI(
            api_key=os.getenv("OPENAI_API_KEY"),
            base_url=os.getenv("OPENAI_BASE_URL") or None,
        )
        self.model = os.getenv("OPENAI_MODEL", "gpt-4.1-mini")

    def generate_text(self, system_prompt: str, user_prompt: str, temperature: float = 0.5) -> tuple[str, int, int]:
        response = self.client.chat.completions.create(
            model=self.model,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt},
            ],
            temperature=temperature,
        )
        input_tokens = response.usage.prompt_tokens if response.usage else 0
        output_tokens = response.usage.completion_tokens if response.usage else 0
        return response.choices[0].message.content or "", input_tokens, output_tokens

    def generate_json(
        self,
        system_prompt: str,
        user_prompt: str,
        schema: type,
        temperature: float = 0.4,
    ) -> tuple[Any, int, int]:
        return _generate_json_with_retry(
            self, system_prompt, user_prompt, schema, temperature
        )


def _generate_json_with_retry(
    provider: LLMProvider,
    system_prompt: str,
    user_prompt: str,
    schema: type,
    temperature: float,
    max_retries: int = 1,
) -> tuple[Any, int, int]:
    full_user_prompt = f"{user_prompt}\n\nReturn only valid JSON. Do not wrap in markdown code blocks."
    total_input = 0
    total_output = 0

    for attempt in range(max_retries + 1):
        try:
            raw, in_tok, out_tok = provider.generate_text(system_prompt, full_user_prompt, temperature)
            total_input += in_tok
            total_output += out_tok
            parsed = _extract_json(raw)
            validated = schema(**parsed)
            return validated, total_input, total_output
        except Exception as e:
            if attempt < max_retries:
                full_user_prompt = (
                    f"Your previous response failed schema validation.\n\n"
                    f"Error: {e}\n\n"
                    f"Return only valid JSON matching this schema.\n"
                    f"Do not wrap in markdown code blocks.\n\n"
                    f"Original prompt: {user_prompt}"
                )
            else:
                raise


def _extract_json(text: str) -> dict:
    text = text.strip()
    json_match = re.search(r"\{.*\}", text, re.DOTALL)
    if json_match:
        text = json_match.group(0)
    return json.loads(text)
