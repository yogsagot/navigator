# Slang

Stuur een slang over een veld naar haar voer. Elke hap maakt haar één vakje langer en levert punten op; botst ze tegen de muur of tegen zichzelf, dan is het spel uit. Kies `≡ > Spellen > Slang`.

## Spelen

Het spel wacht op de eerste pijltoets. Daarna blijft de slang de kant op gaan waarheen ze het laatst is gedraaid:

| Toets | Wat hij doet |
|---|---|
| Pijltoetsen | Draaien. Twee snelle bochten worden allebei onthouden, zodat een krappe U-bocht lukt; recht terug draaien wordt genegeerd |
| `Space`, `F3` | Pauze, of verder (een pijl gaat ook verder) |
| `F2` | Nieuw spel |
| `F4` | Beste scores |
| `F5` | Instellen |
| `Esc` | Sluit het venster |

Het spel pauzeert vanzelf zodra u naar een ander venster gaat. De score, de lengte van de slang, de snelheid en de beste score tot nu toe staan boven het veld. Vul het hele veld en u wint.

## Score

Een hap levert de snelheid op (1 tot 9), het dubbele met muren aan: snellere en moeilijkere spellen scoren meer.

## Beste scores

De tien beste spellen worden bewaard, met muren en zonder muren apart. Een spel dat goed genoeg is voor de lijst, vraagt om uw naam.

## Instellen

| Keuze | Wat hij doet |
|---|---|
| Snelheid | 1 (traagst) tot 9 |
| Muren | Aan: de rand van het veld beëindigt het spel. Uit: de slang komt er aan de overkant uit (en scoort de helft) |

OK begint een nieuw spel. Beide worden in `navigator.ini` bewaard onder `[plugin_snake]` (`speed`, `walls`).
