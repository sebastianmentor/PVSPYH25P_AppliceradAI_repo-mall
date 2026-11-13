"""Gemensam LLM-klient för kursens labbar.

All kod anropar språkmodeller via ett OpenAI-kompatibelt API. Adress, nyckel och
modellnamn läses från miljövariabler (.env), så att samma kod fungerar mot en
lokal modell i Ollama och mot en molnleverantör med gratisnivå. Byt modell genom
att ändra .env, inte koden.
"""

import os
from collections.abc import Mapping
from dataclasses import dataclass

from openai import OpenAI

DEFAULT_LOCAL_BASE_URL = "http://localhost:11434/v1"
DEFAULT_LOCAL_MODEL = "llama3.2:3b"
PROFILES = ("lokal", "moln")


@dataclass(frozen=True)
class ModelProfile:
    """Allt som behövs för att anropa en modell."""

    name: str
    base_url: str
    api_key: str
    model: str


def load_profile(name: str | None = None, env: Mapping[str, str] | None = None) -> ModelProfile:
    """Läs en modellprofil från miljövariablerna.

    Utan namn används LLM_PROFIL (standard: lokal). Anropa load_dotenv() först
    om värdena ligger i en .env-fil.
    """
    env = os.environ if env is None else env
    name = name or env.get("LLM_PROFIL", "lokal")

    if name == "lokal":
        return ModelProfile(
            name="lokal",
            base_url=env.get("LOKAL_BASE_URL") or DEFAULT_LOCAL_BASE_URL,
            api_key="ollama",  # Ollama kräver ingen nyckel, men klienten vill ha en sträng
            model=env.get("LOKAL_MODELL") or DEFAULT_LOCAL_MODEL,
        )

    if name == "moln":
        keys = ("MOLN_BASE_URL", "MOLN_API_KEY", "MOLN_MODELL")
        missing = [key for key in keys if not env.get(key)]
        if missing:
            raise RuntimeError(
                f"Saknar {', '.join(missing)} i .env. Kopiera .env.example till .env "
                "och fyll i värdena för din leverantör."
            )
        return ModelProfile(
            name="moln",
            base_url=env["MOLN_BASE_URL"],
            api_key=env["MOLN_API_KEY"],
            model=env["MOLN_MODELL"],
        )

    raise ValueError(f"Okänd profil {name!r}. Välj en av: {', '.join(PROFILES)}.")


def create_client(profile: ModelProfile) -> OpenAI:
    """Skapa en OpenAI-kompatibel klient för profilen."""
    return OpenAI(base_url=profile.base_url, api_key=profile.api_key)


def ask(question: str, profile: ModelProfile, system: str | None = None) -> str:
    """Ställ en fråga och returnera modellens svar som text."""
    messages = []
    if system:
        messages.append({"role": "system", "content": system})
    messages.append({"role": "user", "content": question})

    response = create_client(profile).chat.completions.create(
        model=profile.model,
        messages=messages,
    )
    return response.choices[0].message.content or ""
