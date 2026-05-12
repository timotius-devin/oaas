import os
from pathlib import Path
from typing import Any

from llm.provider import LLMProvider

PROMPTS_DIR = Path(__file__).parent.parent / "prompts"


def load_prompt(agent_name: str) -> str:
    path = PROMPTS_DIR / f"{agent_name}.md"
    if path.exists():
        return path.read_text()
    return ""


def get_llm_provider(provider_name: str | None = None) -> LLMProvider:
    provider_name = provider_name or os.getenv("LLM_PROVIDER", "openai")

    if provider_name == "openai":
        from llm.openai_provider import OpenAIProvider
        return OpenAIProvider()
    elif provider_name == "anthropic":
        from llm.anthropic_provider import AnthropicProvider
        return AnthropicProvider()
    elif provider_name == "ollama":
        from llm.ollama_provider import OllamaProvider
        return OllamaProvider()
    elif provider_name == "datasaur":
        from llm.datasaur_provider import DatasaurProvider
        return DatasaurProvider()
    else:
        raise ValueError(f"Unknown LLM provider: {provider_name}")
