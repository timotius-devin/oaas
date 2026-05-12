import os
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).parent.parent))

from memory.database import init_db


@pytest.fixture(autouse=True)
def set_test_env(monkeypatch):
    monkeypatch.setenv("SQLITE_DB_PATH", "data/test.db")
    monkeypatch.setenv("LLM_PROVIDER", "openai")
    monkeypatch.setenv("OPENAI_API_KEY", "sk-test")
    monkeypatch.setenv("OPENAI_MODEL", "gpt-4.1-mini")
    os.environ["SQLITE_DB_PATH"] = "data/test.db"


@pytest.fixture(autouse=True)
def setup_db():
    init_db()
    yield
    # Cleanup
    db_path = Path("data/test.db")
    if db_path.exists():
        db_path.unlink()
