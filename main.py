"""Kontrollera att setupen fungerar: ställ en fråga till den valda modellen.

Kör med:  uv run main.py            (profilen i LLM_PROFIL, standard lokal)
          uv run main.py moln       (molnmodellen från .env)
"""

import sys
import time

from dotenv import load_dotenv
from openai import APIConnectionError, APIStatusError

from lab.llm import ask, load_profile

QUESTION = "Förklara vad en AI-agent är i två meningar på svenska."


def main() -> int:
    load_dotenv()
    try:
        profile = load_profile(sys.argv[1] if len(sys.argv) > 1 else None)
    except (RuntimeError, ValueError) as error:
        print(error)
        return 1
    print(f"Profil: {profile.name}, modell: {profile.model}, adress: {profile.base_url}")

    start = time.perf_counter()
    try:
        answer = ask(QUESTION, profile)
    except APIConnectionError:
        print("Fick ingen kontakt med modellen. Är Ollama igång och stämmer adressen i .env?")
        return 1
    except APIStatusError as error:
        print(f"Modellen svarade med fel {error.status_code}. Kontrollera nyckeln och modellen.")
        return 1

    print(answer)
    print(f"Svarstid: {time.perf_counter() - start:.1f} s")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
