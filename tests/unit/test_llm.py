from unittest.mock import MagicMock, patch

import pytest

from llm import get_llm_provider, load_prompt
from llm.openai_provider import _extract_json
from llm.provider import LLMProvider


class TestLoadPrompt:
    def test_load_existing_prompt(self):
        content = load_prompt("planner")
        assert len(content) > 0
        assert "Planner Agent" in content

    def test_load_missing_prompt(self):
        content = load_prompt("nonexistent_agent")
        assert content == ""


class TestExtractJson:
    def test_clean_json(self):
        text = '{"key": "value"}'
        result = _extract_json(text)
        assert result == {"key": "value"}

    def test_json_with_markdown(self):
        text = '```json\n{"key": "value"}\n```'
        result = _extract_json(text)
        assert result == {"key": "value"}

    def test_json_with_text_around(self):
        text = 'Here is the output: {"key": "value"} and more text'
        result = _extract_json(text)
        assert result == {"key": "value"}

    def test_invalid_json_raises(self):
        with pytest.raises(Exception):
            _extract_json("not json at all")


class TestGetLLMProvider:
    @patch.dict("os.environ", {"LLM_PROVIDER": "openai", "OPENAI_API_KEY": "sk-test"})
    def test_openai_provider(self):
        provider = get_llm_provider()
        assert provider.__class__.__name__ == "OpenAIProvider"

    @patch.dict("os.environ", {"LLM_PROVIDER": "anthropic", "ANTHROPIC_API_KEY": "sk-test"})
    def test_anthropic_provider(self):
        provider = get_llm_provider()
        assert provider.__class__.__name__ == "AnthropicProvider"

    @patch.dict("os.environ", {"LLM_PROVIDER": "ollama"})
    def test_ollama_provider(self):
        provider = get_llm_provider()
        assert provider.__class__.__name__ == "OllamaProvider"

    @patch.dict("os.environ", {"LLM_PROVIDER": "datasaur"})
    def test_datasaur_provider(self):
        provider = get_llm_provider()
        assert provider.__class__.__name__ == "DatasaurProvider"

    @patch.dict("os.environ", {"LLM_PROVIDER": "invalid"})
    def test_invalid_provider_raises(self):
        with pytest.raises(ValueError):
            get_llm_provider()
