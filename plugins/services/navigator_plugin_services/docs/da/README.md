# Tjenester

*Værktøjer > Plugins > Tjenester* viser systemets tjenester og styrer dem gennem systemd, OpenRC, runit eller SysVinit.

![Vinduet Tjenester: syv enheder med deres tilstand og om de starter ved opstart](shots/services.svg)

| Tast | Hvad den gør |
|---|---|
| `Enter` | Viser en tjenestes detaljer |
| `F3` | Viser dens log og følger den |
| `F4` | Redigerer dens konfiguration |
| `F5`, `F6`, `F7` | Starter, genstarter, genindlæser |
| `F8`, `Del` | Stopper efter forespørgsel |
| `Ctrl+E`, `Ctrl+D` | Slår start ved opstart til og fra |
| `Ctrl+U` | Viser dine egne tjenester |
| `Ctrl+A` | Viser enheder af alle typer |
| `Ctrl+S` | Filtrerer listen |
| `Ctrl+R` | Læser listen igen |

Ændring af en systemtjeneste kræver som regel root, hvilket du tilbydes.
