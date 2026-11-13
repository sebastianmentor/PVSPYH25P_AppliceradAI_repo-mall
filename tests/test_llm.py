"""Tester för lab.llm. De flesta kör utan nätverk; testet märkt llm anropar en riktig modell."""

import pytest
from dotenv import load_dotenv

from lab.llm import DEFAULT_LOCAL_BASE_URL, DEFAULT_LOCAL_MODEL, ask, load_profile


def test_local_profile_has_defaults():
    profile = load_profile("lokal", env={})
    assert profile.base_url == DEFAULT_LOCAL_BASE_URL
    assert profile.model == DEFAULT_LOCAL_MODEL


def test_profile_is_chosen_from_env():
    env = {"LLM_PROFIL": "lokal", "LOKAL_MODELL": "qwen3:4b"}
    assert load_profile(env=env).model == "qwen3:4b"


def test_cloud_profile_reads_all_values():
    env = {
        "MOLN_BASE_URL": "https://example.com/v1",
        "MOLN_API_KEY": "test-nyckel",
        "MOLN_MODELL": "testmodell",
    }
    profile = load_profile("moln", env=env)
    assert (profile.base_url, profile.api_key, profile.model) == (
        "https://example.com/v1",
        "test-nyckel",
        "testmodell",
    )


def test_cloud_profile_without_key_gives_clear_error():
    env = {"MOLN_BASE_URL": "https://example.com/v1", "MOLN_MODELL": "testmodell"}
    with pytest.raises(RuntimeError, match="MOLN_API_KEY"):
        load_profile("moln", env=env)


def test_unknown_profile_is_rejected():
    with pytest.raises(ValueError, match="Okänd profil"):
        load_profile("gpu-kluster", env={})


@pytest.mark.llm
def test_model_answers():
    """Kör med: uv run pytest -m llm (kräver att modellen i .env är igång)."""
    load_dotenv()
    answer = ask("Svara bara med ordet: hej", load_profile())
    assert answer.strip()
