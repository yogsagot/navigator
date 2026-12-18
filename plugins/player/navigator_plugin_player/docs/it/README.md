# Lettore

Il plugin player riproduce musica in sottofondo mentre si lavora: selezionare brani o intere directory in un pannello
e riprodurli, e una piccola finestra mostra la coda. Usa [mpv](https://mpv.io), che deve essere installato (pacchetto
`mpv`); senza di esso i comandi sono disattivati in grigio e lo segnalano.

## Riproduzione

`Utilità > Plugin > Coda di riproduzione`, o il menu del tasto destro (sotto *Plugin*) di un file audio o di una
directory:

| Comando | Che cosa fa |
|---|---|
| *Riproduci selezione* | Riproduce subito i file selezionati (o quello sotto il cursore), al posto di ciò che era in coda |
| *Aggiungi alla coda* | Li aggiunge dopo ciò che è in coda; li riproduce se non suona nulla |
| *Mostra lettore* | Apre la finestra della coda |
| *Ferma* | Interrompe la riproduzione e svuota la coda |

Una directory viene riprodotta per intero, con tutto ciò che contiene. Le playlist (`.m3u`, `.pls`, `.cue`) vengono
riprodotte come l'elenco che sono.

## Il lettore

La finestra mostra che cosa suona, a che punto è, il volume e la coda (`▶` segna la traccia in riproduzione).
Chiuderla lascia suonare la musica; *Mostra lettore* la riapre. I suoi tasti:

| Tasto | Che cosa fa |
|---|---|
| `Space` | Pausa, o riprende la riproduzione |
| `Enter` | Riproduce la traccia sotto il cursore |
| `Ctrl+Right` / `Ctrl+Left` | Traccia successiva / precedente |
| `Right` / `Left` | Avanti / indietro nel brano (5 secondi) |
| `Gray +` / `Gray -` | Alza / abbassa il volume |
| `Ins` | Aggiunge alla coda la selezione del pannello |
| `Del` | Toglie dalla coda la traccia sotto il cursore |

Gli stessi comandi sono nel menu *Lettore* della finestra, e si possono riassegnare in
`Opzioni > Configurazione > Assegnazione tasti`.

## Quando Navigator termina

La musica si ferma. Con `stop_on_exit` disattivato continua a suonare, e il Navigator successivo riprende la stessa
coda.

## Impostazioni

In `navigator.ini`, sotto `[plugin_player]`:

| Impostazione | Che cosa fa |
|---|---|
| `enter_plays` | `Enter` su un file audio lo riproduce, al posto di ciò che dice `extensions.ini` (disattivato all'inizio) |
| `stop_on_exit` | La musica si ferma quando Navigator termina (attivato all'inizio) |
| `mpv_options` | Le opzioni con cui viene avviato mpv (`--no-video` all'inizio: solo audio) |
| `seek_seconds` | Di quanto si spostano nel brano `Left` e `Right` (5) |
