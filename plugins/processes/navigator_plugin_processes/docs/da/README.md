# Procesliste

*Værktøjer > Plugins > Procesliste* viser de kørende processer.

![Vinduet Procesliste: otte processer med deres bruger, tilstand, CPU-andel, hukommelse og kommando](shots/process-list.svg)

| Tast | Hvad den gør |
|---|---|
| Skrivning, `F4` | Filtrerer listen til de processer, hvis kommando, navn, bruger eller nummer indeholder teksten; `Esc` rydder det |
| `Ctrl+T` | Viser processerne som et træ af forældre og børn |
| `Ctrl+H` | Viser kun dine egne processer |
| `Ctrl+P`, `Ctrl+U`, `Ctrl+E`, `Ctrl+L`, `Ctrl+Z`, `Ctrl+N` | Sorterer efter nummer, bruger, tilstand, CPU-belastning, hukommelse, kommando |
| `Left`, `Right` | Ruller lange kommandoer |
| `F3` | Viser en proces' detaljer |
| `F7` | Sender et signal, du vælger |
| `F8`, `Del` | Afslutter processen efter forespørgsel |
| `Ctrl+R` | Læser listen igen |

Et klik på en kolonnes titel sorterer efter den. Når et signal afvises på grund af manglende rettigheder, tilbydes du at sende
det som root.

## Systemmonitor

*Værktøjer > Plugins > Systemmonitor* viser belastningen på hver processor, den brugte hukommelse og swap samt de temperaturer
og blæserhastigheder, maskinen rapporterer.

![Vinduet Systemmonitor: en bjælke for hver processor, hukommelse og swap og to temperaturer](shots/system-monitor.svg)
