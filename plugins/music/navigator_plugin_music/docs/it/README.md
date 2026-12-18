# Musica

Il plugin music legge i tag dei brani — MP3, FLAC, Ogg, Opus, M4A e altri —, li mostra nei pannelli, rinomina i brani
in base a essi e li modifica.

## Nei pannelli

Il riquadro *Impostazione colonne* (`Alt+K`) offre, per la vista dettagliata, *Artista*, *Album*, *Titolo*, *Traccia*
(`3/12`) e *Durata* (`3:45`), tutte disattivate all'inizio. `Alt+B` (ordinamento) offre *per album e traccia*: per
artista dell'album, album, disco e traccia, come si ascolta un album.

I brani vengono letti solo mentre è mostrata una di queste colonne, o il pannello è ordinato per album, quindi una
directory in cui non le si usa non costa nulla.

## Rinomina per tag

Selezionare i brani e scegliere `Utilità > Plugin > Tag musicali > Rinomina per tag...` (anche in
`File > Strumenti rinomina`). Si apre il riquadro di rinomina multipla (`Alt+A`) con i tag di ogni brano come campi
della maschera del nome, a partire da `[F:track] - [F:title]`: `track01.mp3` diventa `01 - Hells Bells.mp3`.
Modificare la maschera a piacere:

| Campo | Che cosa inserisce |
|---|---|
| `[F:artist]`, `[F:albumartist]` | L'artista, l'artista dell'album |
| `[F:album]`, `[F:title]`, `[F:genre]` | L'album, il titolo del brano, il suo genere |
| `[F:track]`, `[F:disc]` | Il numero della traccia, su due cifre (`03`); il numero del disco |
| `[F:year]` | L'anno |

Una `/` in un tag (`AC/DC`) diventa `_`, e un brano privo di un tag lascia vuoto quel campo. Tutto ciò che fa il
riquadro è disponibile: l'anteprima di ogni nuovo nome, i controlli e `Ctrl+Z`.

## Modifica tag

`Utilità > Plugin > Tag musicali > Modifica tag...`, o *Musica: modifica tag...* nel menu del tasto destro di un brano
(sotto *Plugin*), mostra titolo, artista, album, artista dell'album, anno, traccia, disco e genere. Con più brani
selezionati, un campo mostra ciò che hanno tutti in comune ed è vuoto dove differiscono: vengono scritti solo i campi
modificati, in ogni brano selezionato. Svuotare un campo che avevano tutti rimuove quel tag.

I brani vengono scritti in un thread, con un riquadro di avanzamento quando sono molti. `File > Annulla` (`Ctrl+Z`)
ripristina i vecchi tag.

Il plugin richiede il pacchetto Python `mutagen`; senza di esso i comandi sono disattivati in grigio e lo segnalano.
