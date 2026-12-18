# Spiller

Utvidelsen player spiller musikk i bakgrunnen mens du arbeider: merk sanger eller hele mapper i et panel og spill
dem, og et lite vindu viser køen. Den bruker [mpv](https://mpv.io), som må være installert (pakken `mpv`); uten den
er kommandoene grået ut og sier det.

## Avspilling

`Verktøy > Utvidelser > Avspillingskø`, eller høyreklikkmenyen (under *Utvidelser*) til en lydfil eller en mappe:

| Kommando | Hva den gjør |
|---|---|
| *Spill merkede* | Spiller de merkede filene (eller den under markøren) nå, i stedet for det som sto i køen |
| *Legg til i køen* | Legger dem etter det som står i køen; spiller dem hvis ingenting spilles |
| *Vis spilleren* | Åpner køens vindu |
| *Stopp* | Stopper avspillingen og tømmer køen |

En mappe spilles hel, med alt som er i den. Spillelister (`.m3u`, `.pls`, `.cue`) spilles som listen de er.

## Spilleren

Vinduet viser hva som spilles, hvor langt det har kommet, volumet og køen (`▶` markerer sporet som spilles). Lukker
du det, spiller musikken videre; *Vis spilleren* åpner det igjen. Tastene:

| Tast | Hva den gjør |
|---|---|
| `Space` | Pause, eller spill igjen |
| `Enter` | Spill sporet under markøren |
| `Ctrl+Right` / `Ctrl+Left` | Neste / forrige spor |
| `Right` / `Left` | Spol fremover / bakover (5 sekunder) |
| `Gray +` / `Gray -` | Volum opp / ned |
| `Ins` | Legg panelets merkede filer til i køen |
| `Del` | Fjern sporet under markøren fra køen |

De samme finnes i vinduets meny *Spiller*, og kan bindes om i `Alternativer > Konfigurasjon > Tastebindinger`.

## Når Navigator avsluttes

Musikken stopper. Med `stop_on_exit` av spiller den videre, og neste Navigator tar opp den samme køen.

## Innstillinger

I `navigator.ini`, under `[plugin_player]`:

| Innstilling | Hva den gjør |
|---|---|
| `enter_plays` | `Enter` på en lydfil spiller den, i stedet for det `extensions.ini` sier (av i begynnelsen) |
| `stop_on_exit` | Musikken stopper når Navigator avsluttes (på i begynnelsen) |
| `mpv_options` | Hva mpv startes med (`--no-video` i begynnelsen: bare lyd) |
| `seek_seconds` | Hvor langt `Left` og `Right` spoler (5) |
