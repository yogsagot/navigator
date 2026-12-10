# Verzeichnisbäume

Ein Baum zeigt Verzeichnisse, die darin enthaltenen eingerückt darunter.

| Taste | Wirkung |
|---|---|
| `Up`, `Down` | Den Cursor bewegen |
| `Right` | Das Verzeichnis öffnen und hineingehen |
| `Left` | Zu dem Verzeichnis gehen, in dem es liegt |
| `+`, `-` oder `Space` | Das Verzeichnis öffnen oder schließen |
| `*` | Jedes Verzeichnis öffnen |
| `Enter` | Das Verzeichnis wählen |
| `Ctrl+S` | Suchen: den Anfang eines Namens eintippen; `/` sucht im gefundenen Verzeichnis weiter |

Ein Baum zeigt versteckte Verzeichnisse, wenn das Panel es tut (`Ctrl+H`).

## Der Baum neben einem Panel

`Ctrl+T` setzt einen Baum an die Stelle des Panels, das nicht aktiv ist. Er folgt dem aktiven Panel, und das Panel
folgt ihm: Bleibt der Cursor im Baum auf einem Verzeichnis stehen, zeigt das Panel dieses Verzeichnis. Ist
*Auto-Verz.-Wechsel* auf der Seite [Dateipanels](settings.md#dateipanels) der Einstellungen nicht angekreuzt, tut
das nur `Enter`.

![Der Verzeichnisbaum an der Stelle eines Panels, darunter der Pfad des Verzeichnisses und die Anzahl seiner Dateien](shots/tree-panel.svg)

## Verzeichnis wechseln

`Alt+T` öffnet einen Baum in einem Dialog, in dem Sie das Verzeichnis des aktiven Panels wählen. *NeuVz* legt ein
Verzeichnis unter dem Cursor an, und *Neu* liest den Baum neu ein.

![Der Dialog Verzeichnis wählen: links der Baum mit dem Cursor auf src, rechts seine Schaltflächen](shots/change-directory.svg)

## Das Baumfenster

![Das Fenster Verzeichnisbaum: die Verzeichnisse des Projekts, src geöffnet und unter dem Cursor, unten die Anzahl der Dateien darin und ihre Größe](shots/tree-window.svg)

*Laufwerk > Verzeichnisbaum* öffnet den Baum in einem eigenen Fenster auf dem Desktop, das offen bleibt, während
Sie anderswo arbeiten. `Enter` auf einem Verzeichnis schickt das aktive Panel des aktiven Dateimanagers dorthin.
Das Fenster hat ein eigenes Menü *Baum* mit *Neu einlesen* (`Ctrl+R`), *Schnellsuche* (`Ctrl+S`) und
*Schließen*; auch `Esc` schließt es.
