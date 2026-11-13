# AGENTS.md

Instruktioner för AI-kodassistenter (GitHub Copilot, Claude Code, Codex m.fl.) som
arbetar i det här repot. Filen läses av assistenten, men den gäller lika mycket för
människor. Uppdatera den när projektet får nya konventioner.

## Projektet

Labbrepo för kursen Applicerad AI. Python 3.12+ och uv. Språkmodeller anropas via ett
OpenAI-kompatibelt API med modulen `lab/llm.py`, och inställningarna läses från `.env`.

## Kommandon

| Vad | Kommando |
|---|---|
| Installera beroenden | `uv sync` |
| Köra programmet | `uv run main.py` |
| Köra tester (utan nätverk) | `uv run pytest` |
| Köra tester mot riktig modell | `uv run pytest -m llm` |
| Lint | `uv run ruff check .` |
| Formatera | `uv run ruff format .` |
| Lägga till ett paket | `uv add <paket>` (aldrig `pip install`) |

Kör `uv run ruff check .` och `uv run pytest` innan du säger att en ändring är klar.

## Regler

- **Hemligheter:** läs, skriv ut eller checka aldrig in `.env`. Nya inställningar läggs
  till i `.env.example` utan riktiga värden.
- **Inga betalda tjänster.** Koden ska fungera med en lokal modell i Ollama. Hårdkoda
  inte leverantör, modellnamn eller adress. Använd `load_profile()` och `create_client()`
  i `lab/llm.py`.
- **Inga personuppgifter** i promptar, testdata eller loggar.
- **Tester först:** skriv eller uppdatera ett test innan du ändrar beteende. Tester som
  anropar en riktig modell märks med `@pytest.mark.llm`.
- **Små ändringar:** en sak i taget, och ändra inte kod som inte rör uppgiften.
- **Beroenden:** fråga innan du lägger till ett nytt paket.
- **AI-logg:** `AI-logg.md` skrivs av studenten. Du får föreslå en rad (verktyg och vad
  du gjorde), men fyll aldrig i hur resultatet verifierades. Det ska studenten göra själv.

## Kodstil

- Engelska identifierare. Svenska kommentarer och docstrings går bra, men var konsekvent.
- Typannoteringar (`list[str]`, `X | None`), f-strängar och `pathlib`.
- Koden ska passera `ruff check`.
- Korta funktioner med tydliga namn hellre än långa kommentarer.

## Struktur

```
lab/          # kod som återanvänds mellan labbarna
tests/        # pytest-tester
main.py       # kontrollerar att setupen fungerar
AI-logg.md    # studentens logg över AI-användning
kompetenskarta.md  # studentens kompetenskarta (L1 och L18)
.env.example  # mall för .env (utan hemligheter)
```
