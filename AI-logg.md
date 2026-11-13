# AI-användningslogg

**Namn:** <ditt namn>  
**Repo / uppgift:** <t.ex. labbar, uppgift A eller grupprojekt C>

AI-verktyg är tillåtna i kursen, men du ansvarar för all kod och text du lämnar in och
ska kunna förklara den. Loggen visar vilka verktyg du använt, till vad och hur du har
kontrollerat resultatet. Den krävs i uppgift A och i grupprojektet C.

## Så fyller du i loggen

- **Fyll i löpande**, helst i samma commit som ändringen. Det är svårt att komma ihåg
  i efterhand.
- **En rad per tillfälle eller större användning räcker.** Autokomplettering av enstaka
  rader behöver inte loggas, men en funktion, ett test eller ett textstycke som AI har
  skrivit ska loggas.
- **Verifieringen är det viktigaste.** Skriv vad du faktiskt gjorde för att kontrollera
  resultatet, t.ex. ”nytt pytest-test för tom lista, gick igenom” eller ”jämförde med
  kompendiet och rättade definitionen”. ”Såg rimligt ut” räcker inte.
- **Skriv när AI hade fel.** Buggar, påhittade funktioner eller källor som inte finns är
  värdefulla att notera och räknas inte emot dig.
- **Klistra aldrig in** API-nycklar, lösenord eller personuppgifter i ett AI-verktyg.

**I grupprojektet (C)** ligger loggen i `docs/AI-logg.md` och är gemensam för teamet.
Lägg då till kolumnen *Vem* först i tabellen.

## Logg

| Datum | Verktyg | Vad jag bad om / använde det till | Hur jag verifierade resultatet | Vad jag ändrade själv |
|---|---|---|---|---|
| 2026-11-26 | Copilot (agentläge) | Implementera `parse_date()` enligt specen i issue #3. Testerna fanns redan. | Körde `uv run pytest`. 2 av 5 tester föll på datum utan nollor (`2026-1-5`). | Lade till ett test för skottdag och rättade formatsträngen själv. |
| 2026-12-03 | Copilot Chat | Förklaring av varför A* med en tillåten heuristik hittar kortaste vägen. | Jämförde med kompendiet L4 och spårade en liten graf för hand. | – (bara förklaring, ingen kod) |
| | | | | |

<!-- Lägg till nya rader överst eller nederst, men var konsekvent. -->

## Sammanfattning (fylls i vid inlämning)

- **Verktyg jag har använt:**
- **Där AI hjälpte mest:**
- **Där AI hade fel eller ledde fel, och hur jag upptäckte det:**
- **Delar jag har skrivit helt själv:**
- **Vad jag gör annorlunda nästa gång:**
