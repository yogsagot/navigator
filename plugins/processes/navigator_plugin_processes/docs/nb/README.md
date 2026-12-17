# Prosessliste

*Verktøy > Utvidelser > Prosessliste* viser prosessene som kjører.

![Vinduet Prosessliste: åtte prosesser med bruker, tilstand, CPU-andel, minne og kommando](shots/process-list.svg)

| Tast | Hva den gjør |
|---|---|
| Skriving, `F4` | Filtrerer listen til prosessene der kommandoen, navnet, brukeren eller nummeret inneholder teksten; `Esc` tømmer det |
| `Ctrl+T` | Viser prosessene som et tre av foreldre og barn |
| `Ctrl+H` | Viser bare dine egne prosesser |
| `Ctrl+P`, `Ctrl+U`, `Ctrl+E`, `Ctrl+L`, `Ctrl+Z`, `Ctrl+N` | Sorterer etter nummer, bruker, tilstand, CPU-belastning, minne, kommando |
| `Left`, `Right` | Ruller lange kommandoer |
| `F3` | Viser detaljene om en prosess |
| `F7` | Sender et signal du velger |
| `F8`, `Del` | Avslutter prosessen, etter å ha spurt |
| `Ctrl+R` | Leser listen på nytt |

Et klikk på en kolonnes tittel sorterer etter den. Når et signal nektes på grunn av manglende tillatelse, får du
tilbud om å sende det som root.

## Systemmonitor

*Verktøy > Utvidelser > Systemmonitor* viser belastningen på hver prosessor, minnet og vekselminnet som er i bruk, og
temperaturene og viftehastighetene maskinen melder.

![Vinduet Systemmonitor: en søyle for hver prosessor, minne og vekselminne, og to temperaturer](shots/system-monitor.svg)
