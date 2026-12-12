import pytest

from steele.config import get_database_url


def test_get_database_url(monkeypatch):
    monkeypatch.setenv("DATABASE_URL", "test-database-url")

    assert get_database_url() == "test-database-url"


def test_missing_database_url(monkeypatch):
    monkeypatch.delenv("DATABASE_URL", raising=False)

    with pytest.raises(RuntimeError, match="DATABASE_URL"):
        get_database_url()


def test_empty_database_url(monkeypatch):
    monkeypatch.setenv("DATABASE_URL", "")

    with pytest.raises(RuntimeError, match="DATABASE_URL"):
        get_database_url()