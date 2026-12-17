# Processlista

*Verktyg > Insticksprogram > Processlista* visar de processer som körs.

![Fönstret Processlista: åtta processer med deras användare, tillstånd, CPU-andel, minne och kommando](shots/process-list.svg)

| Tangent | Vad den gör |
|---|---|
| Skriva, `F4` | Filtrera listan till de processer vars kommando, namn, användare eller nummer innehåller texten; `Esc` tömmer filtret |
| `Ctrl+T` | Visa processerna som ett träd av föräldrar och barn |
| `Ctrl+H` | Visa bara dina egna processer |
| `Ctrl+P`, `Ctrl+U`, `Ctrl+E`, `Ctrl+L`, `Ctrl+Z`, `Ctrl+N` | Sortera efter nummer, användare, tillstånd, CPU-belastning, minne, kommando |
| `Left`, `Right` | Rulla långa kommandon |
| `F3` | Visa detaljerna för en process |
| `F7` | Skicka en signal som du väljer |
| `F8`, `Del` | Avsluta processen, efter att ha frågat |
| `Ctrl+R` | Läs in listan igen |

Ett klick på en kolumns rubrik sorterar efter den. När en signal nekas i brist på behörighet erbjuds du att skicka
den som root.

## Systemmonitor

*Verktyg > Insticksprogram > Systemmonitor* visar belastningen på varje processor, minnet och växlingsutrymmet som används, och de
temperaturer och fläkthastigheter som datorn rapporterar.

![Fönstret Systemmonitor: en stapel för varje processor, minne och växlingsutrymme, och två temperaturer](shots/system-monitor.svg)
