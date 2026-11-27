# Applicerad AI – labbrepo

Mall för dina labbar i kursen Applicerad AI. Repot innehåller en färdig uv-miljö, en
gemensam LLM-klient som fungerar mot både en lokal modell och en molnmodell, tester,
lint och instruktioner till din AI-kodassistent (`AGENTS.md`).

Förutsätter att du har följt kursens installationsguide (Python 3.12+, uv, Git,
GitHub CLI och Ollama med en nedladdad modell).

## Kom igång

1. Skapa ditt eget repo från mallen. Klicka **Use this template → Create a new repository**
   på GitHub och välj **Private**, eller kör:

   ```bash
   gh repo create applicerad-ai-labbar --private --template https://github.com/sebastianmentor/PVSPYH25P_AppliceradAI_repo-mall --clone
   cd applicerad-ai-labbar
   ```

2. Installera beroendena. uv skapar den virtuella miljön `.venv` och filen `uv.lock`:

   ```bash
   uv sync
   ```

3. Skapa din `.env` från mallen och fyll i värdena:

   ```bash
   cp .env.example .env
   ```

   På Windows i PowerShell: `Copy-Item .env.example .env`.
   `.env` finns i `.gitignore` och ska aldrig checkas in.

4. Kontrollera att allt fungerar:

   ```bash
   uv run pytest          # testerna ska gå igenom utan nätverk
   uv run ruff check .    # inga lintfel
   uv run main.py         # svar från den lokala modellen
   uv run main.py moln    # svar från molnmodellen (kräver nyckel i .env)
   ```

5. Checka in `uv.lock` och pusha:

   ```bash
   git add .
   git commit -m "Setup klar"
   git push
   ```

   Kontrollera på github.com att `.env` inte finns i repot.

## Byta modell

All kod hämtar modellen via `lab/llm.py`:

```python
from dotenv import load_dotenv

from lab.llm import ask, load_profile

load_dotenv()
print(ask("Vad är en heuristik?", load_profile()))  # profilen i LLM_PROFIL
print(ask("Vad är en heuristik?", load_profile("moln")))  # molnmodellen
```

Byt modell genom att ändra `.env` (`LLM_PROFIL`, `LOKAL_MODELL`, `MOLN_MODELL`), inte koden.
Behöver du fler parametrar (streaming, strukturerad output, verktyg) använder du
`create_client(profile)` och anropar OpenAI-klienten direkt.

## Struktur

| Sökväg | Innehåll |
|---|---|
| `lab/` | Kod som återanvänds mellan labbarna, t.ex. `llm.py` |
| `tests/` | pytest-tester. Tester märkta `llm` körs bara med `uv run pytest -m llm` |
| `main.py` | Kontroll av setupen |
| `AGENTS.md` | Konventioner för AI-kodassistenter och för dig |
| `AI-logg.md` | Din AI-användningslogg. Fyll i löpande från L2 och lämna in i uppgift A och C |
| `kompetenskarta.md` | Din kompetenskarta. Fylls i under L1 och följs upp i L18 |
| `.env.example` | Vilka inställningar som behövs, utan hemligheter |
| `.github/workflows/ci.yml` | Kör ruff och pytest vid varje push och pull request |

Lägg gärna varje labb i en egen mapp eller modul (t.ex. `lab/search.py` i L4) och
testerna i `tests/`.

## Felsökning

| Problem | Lösning |
|---|---|
| `Fick ingen kontakt med modellen` | Starta Ollama (`ollama serve`) och kontrollera `LOKAL_BASE_URL`. |
| `model not found` / fel 404 | Kontrollera modellnamnet. Lokalt: `ollama list`. Moln: leverantörens modellkatalog. |
| Fel 401 | Fel eller saknad nyckel i `.env`. Inga citattecken eller mellanslag runt värdet. |
| Fel 429 | Gratisnivåns rate limit. Vänta en stund eller byt till den lokala modellen. |
| `Saknar MOLN_API_KEY i .env` | Kopiera `.env.example` till `.env` och fyll i nyckeln. |
