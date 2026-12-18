# Reproductor

El connector player reprodueix música en segon pla mentre treballeu: seleccioneu cançons o directoris sencers en un plafó i reproduïu-los, i una finestra petita mostra la cua. Fa servir [mpv](https://mpv.io), que cal tenir instal·lat (el paquet `mpv`); sense ell les ordres apareixen en gris i ho diuen.

## Reproducció

`Utilitats > Connectors > Cua de reproducció`, o el menú contextual (sota *Connectors*) d'un fitxer de so o d'un directori:

| Ordre | Què fa |
|---|---|
| *Reprodueix la selecció* | Reprodueix ara els fitxers seleccionats (o el que hi ha sota el cursor), en lloc del que hi havia a la cua |
| *Afegeix a la cua* | Els afegeix després del que hi ha a la cua; els reprodueix si no sona res |
| *Mostra el reproductor* | Obre la finestra de la cua |
| *Atura* | Atura la reproducció i buida la cua |

Un directori es reprodueix sencer, amb tot el que conté. Les llistes de reproducció (`.m3u`, `.pls`, `.cue`) es reprodueixen com la llista que són.

## El reproductor

La finestra mostra què sona, fins on ha arribat, el volum i la cua (`▶` marca la pista que sona). Tancar-la deixa la música sonant; *Mostra el reproductor* la torna a obrir. Les seves tecles:

| Tecla | Què fa |
|---|---|
| `Space` | Pausa, o torna a reproduir |
| `Enter` | Reprodueix la pista sota el cursor |
| `Ctrl+Right` / `Ctrl+Left` | Pista següent / anterior |
| `Right` / `Left` | Avança / retrocedeix (5 segons) |
| `Gray +` / `Gray -` | Apuja / abaixa el volum |
| `Ins` | Afegeix la selecció del plafó a la cua |
| `Del` | Treu de la cua la pista sota el cursor |

Les mateixes ordres són al menú *Reproductor* de la finestra, i es poden reassignar a `Opcions > Configuració > Dreceres de teclat`.

## Quan Navigator es tanca

La música s'atura. Amb `stop_on_exit` desactivat continua sonant, i el Navigator següent reprèn la mateixa cua.

## Configuració

A `navigator.ini`, sota `[plugin_player]`:

| Paràmetre | Què fa |
|---|---|
| `enter_plays` | `Enter` sobre un fitxer de so el reprodueix, en lloc del que diu `extensions.ini` (desactivat al principi) |
| `stop_on_exit` | La música s'atura quan Navigator es tanca (activat al principi) |
| `mpv_options` | Amb què s'inicia mpv (`--no-video` al principi: només so) |
| `seek_seconds` | Quant avancen o retrocedeixen `Left` i `Right` (5) |
