# Musik

Das Plugin music liest die Tags Ihrer Lieder – MP3, FLAC, Ogg, Opus, M4A und andere –, zeigt sie in den Panels, benennt Lieder danach um und bearbeitet sie.

## In den Panels

Das Fenster *Spalten einrichten* (`Alt+K`) bietet für die ausführliche Ansicht *Interpret*, *Album*, *Titel*, *Stück* (`3/12`) und *Länge* (`3:45`), anfangs alle ausgeschaltet. `Alt+B` (Sortierreihenfolge) bietet *nach Album und Stück*: nach Album-Interpret, Album, CD und Stück, so wie ein Album abgespielt wird.

Die Lieder werden nur gelesen, solange eine dieser Spalten angezeigt wird oder das Panel nach Album sortiert ist; ein Verzeichnis, in dem Sie sie nicht nutzen, kostet also nichts.

## Nach Tags umbenennen

Markieren Sie Lieder und wählen Sie `Extras > Plugins > Lieder-Tags > Nach Tags umbenennen...` (auch unter `Datei > Umbenennungs-Werkzeuge`). Das öffnet das Fenster zum mehrfachen Umbenennen (`Alt+A`) mit den Tags jedes Liedes als Feldern der Namensmaske, beginnend mit `[F:track] - [F:title]`: Aus `track01.mp3` wird `01 - Hells Bells.mp3`. Ändern Sie die Maske nach Belieben:

| Feld | Was es einsetzt |
|---|---|
| `[F:artist]`, `[F:albumartist]` | Den Interpreten, den Interpreten des Albums |
| `[F:album]`, `[F:title]`, `[F:genre]` | Das Album, den Titel des Liedes, sein Genre |
| `[F:track]`, `[F:disc]` | Die Stücknummer, zweistellig (`03`); die CD-Nummer |
| `[F:year]` | Das Jahr |

Ein `/` in einem Tag (`AC/DC`) wird zu `_`, und bei einem Lied ohne das Tag bleibt dieses Feld leer. Alles, was das Fenster kann, steht zur Verfügung: die Vorschau jedes neuen Namens, die Prüfungen und `Ctrl+Z`.

## Tags bearbeiten

`Extras > Plugins > Lieder-Tags > Tags bearbeiten...` oder *Musik: Tags bearbeiten...* im Kontextmenü eines Liedes (unter *Plugins*) zeigt Titel, Interpret, Album, Album-Interpret, Jahr, Stück, CD und Genre. Sind mehrere Lieder markiert, zeigt ein Feld, was alle gemeinsam haben, und bleibt leer, wo sie sich unterscheiden: Nur die Felder, die Sie ändern, werden geschrieben, und zwar in jedes markierte Lied. Leeren Sie ein Feld, das alle hatten, wird dieses Tag entfernt.

Die Lieder werden in einem eigenen Thread geschrieben, bei vielen mit einem Fortschrittsfenster. `Datei > Rückgängig` (`Ctrl+Z`) stellt die alten Tags wieder her.

Das Plugin braucht das Python-Paket `mutagen`; ohne es sind die Befehle ausgegraut und sagen das.
