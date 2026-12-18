# Afspiller

Pluginet player afspiller musik i baggrunden, mens du arbejder: markér sange eller hele mapper i et panel og afspil dem, og et lille vindue viser køen. Det bruger [mpv](https://mpv.io), som skal være installeret (pakken `mpv`); uden det er kommandoerne grå og siger det.

## Afspilning

`Værktøjer > Plugins > Afspilningskø`, eller højrekliksmenuen (under *Plugins*) for en lydfil eller en mappe:

| Kommando | Hvad den gør |
|---|---|
| *Afspil markerede* | Afspiller de markerede filer (eller den under markøren) nu, i stedet for det, der stod i køen |
| *Tilføj til køen* | Tilføjer dem efter det, der står i køen; afspiller dem, hvis intet spiller |
| *Vis afspiller* | Åbner køens vindue |
| *Stop* | Stopper afspilningen og tømmer køen |

En mappe afspilles hel, med alt, hvad den indeholder. Afspilningslister (`.m3u`, `.pls`, `.cue`) afspilles som den liste, de er.

## Afspilleren

Vinduet viser, hvad der spiller, hvor langt det er nået, lydstyrken og køen (`▶` markerer det nummer, der spiller). Lukker du det, spiller musikken videre; *Vis afspiller* åbner det igen. Dets taster:

| Tast | Hvad den gør |
|---|---|
| `Space` | Pause, eller spil igen |
| `Enter` | Afspil nummeret under markøren |
| `Ctrl+Right` / `Ctrl+Left` | Næste / forrige nummer |
| `Right` / `Left` | Spol frem / tilbage (5 sekunder) |
| `Gray +` / `Gray -` | Lydstyrke op / ned |
| `Ins` | Tilføj panelets markering til køen |
| `Del` | Fjern nummeret under markøren fra køen |

De samme findes i vinduets menu *Afspiller* og kan bindes om i `Valg > Konfiguration > Tastebindinger`.

## Når Navigator afsluttes

Musikken stopper. Med `stop_on_exit` slået fra spiller den videre, og den næste Navigator overtager den samme kø.

## Indstillinger

I `navigator.ini`, under `[plugin_player]`:

| Indstilling | Hvad den gør |
|---|---|
| `enter_plays` | `Enter` på en lydfil afspiller den i stedet for det, `extensions.ini` siger (slået fra fra start) |
| `stop_on_exit` | Musikken stopper, når Navigator afsluttes (slået til fra start) |
| `mpv_options` | Hvad mpv startes med (`--no-video` fra start: kun lyd) |
| `seek_seconds` | Hvor langt `Left` og `Right` spoler (5) |
