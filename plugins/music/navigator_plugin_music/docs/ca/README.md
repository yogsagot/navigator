# Música

El connector music llegeix les etiquetes de les vostres cançons —MP3, FLAC, Ogg, Opus, M4A i d'altres—, les mostra als plafons, reanomena les cançons segons aquestes etiquetes i les edita.

## Als plafons

El quadre *Configuració de columnes* (`Alt+K`) té, per a la vista detallada, *Artista*, *Àlbum*, *Títol*, *Pista* (`3/12`) i *Durada* (`3:45`), totes desactivades al principi. `Alt+B` (l'ordre del plafó) té *per àlbum i pista*: per artista de l'àlbum, àlbum, disc i pista, tal com sona un àlbum.

Les cançons només es llegeixen mentre es mostra alguna d'aquestes columnes o el plafó està ordenat per àlbum, de manera que un directori on no les feu servir no costa res.

## Reanomena per etiquetes

Marqueu cançons i trieu `Utilitats > Connectors > Etiquetes de música > Reanomena per etiquetes...` (també a `Fitxer > Eines de reanomenament`). S'obre el quadre de reanomenament múltiple (`Alt+A`) amb les etiquetes de cada cançó com a camps de la màscara de nom, començant per `[F:track] - [F:title]`: `track01.mp3` esdevé `01 - Hells Bells.mp3`. Canvieu la màscara com vulgueu:

| Camp | Què hi posa |
|---|---|
| `[F:artist]`, `[F:albumartist]` | L'artista, l'artista de l'àlbum |
| `[F:album]`, `[F:title]`, `[F:genre]` | L'àlbum, el títol de la cançó, el seu gènere |
| `[F:track]`, `[F:disc]` | El número de pista, de dues xifres (`03`); el número de disc |
| `[F:year]` | L'any |

Una `/` en una etiqueta (`AC/DC`) esdevé `_`, i una cançó sense l'etiqueta deixa aquell camp buit. Tot el que fa el quadre hi és: la previsualització de cada nom nou, les comprovacions i `Ctrl+Z`.

## Edita les etiquetes

`Utilitats > Connectors > Etiquetes de música > Edita les etiquetes...`, o *Música: edita les etiquetes...* al menú contextual d'una cançó (sota *Connectors*), mostra el títol, l'artista, l'àlbum, l'artista de l'àlbum, l'any, la pista, el disc i el gènere. Amb diverses cançons marcades, un camp mostra el que tenen totes, i és buit on difereixen: només s'escriuen els camps que canvieu, a cada cançó marcada. Buidar un camp que tenien totes elimina aquesta etiqueta.

Les cançons s'escriuen en un fil a part, amb un quadre de progrés quan són moltes. `Fitxer > Desfés` (`Ctrl+Z`) torna les etiquetes antigues.

El connector necessita el paquet de Python `mutagen`; sense ell les ordres apareixen en gris i ho diuen.
