# Fenster

Dateimanager, Betrachter, Editoren und Werkzeuge öffnen sich jeweils in einem eigenen Fenster auf dem Desktop. Das
Menü *Fenster* ordnet sie an.

## Mit Fenstern arbeiten

| Taste | Wirkung |
|---|---|
| `F9` | Zum nächsten Fenster gehen |
| `Shift+F9` | Zum vorigen Fenster gehen |
| `Alt+0` | Die Fenster auflisten |
| `Alt+Z` | Das Fenster auf den ganzen Desktop vergrößern und zurück |
| `Ctrl+F5` | Das Fenster mit den Pfeilen verschieben oder mit `Shift` und den Pfeilen seine Größe ändern; `Enter` behält es bei, `Esc` setzt es zurück |
| `Ctrl+F4` | Das Fenster schließen |

*Fenster > Nebeneinander* und *Überlappend* ordnen alle Fenster auf einmal an, und *Alle schließen* schließt sie
alle. Mit der Maus ziehen Sie ein Fenster an seinem oberen Rand, ändern seine Größe an der unteren rechten Ecke
und holen ein Fenster durch Klicken nach vorn.

Jedes Fenster hat eine Nummer, die in der Fensterliste angezeigt wird.

## Zwei Ansichten eines Textes

*Fenster > Neue Ansicht* oder *Editor > Datei > Neue Ansicht* öffnet ein zweites Fenster auf den Text des
vorderen Editors. Beide zeigen denselben Text: Was Sie in einem tippen, erscheint im anderen, und sie teilen einen
Rückgängig-Verlauf und ein Speichern. Jedes hat seinen eigenen Cursor, Bildlauf und Block, sodass Sie an zwei
Stellen einer langen Datei zugleich arbeiten können.

## Vorgänge im Hintergrund

Ein Kopieren, Verschieben oder Löschen lässt sich mit *Hintergrund* in seinem Fortschrittsdialog in den
Hintergrund schicken. Eine Prozentzahl auf der Menüleiste zeigt dann, wie weit er ist, und ein `?`, dass er auf
eine Antwort wartet. *Fenster > Hintergrundvorgang* oder ein Klick auf die Prozentzahl holt den Fortschrittsdialog
wieder hervor; laufen mehrere Vorgänge, listet es sie zuerst auf, die ältesten zuerst, mit dem Cursor auf einem,
der auf eine Antwort wartet.

## Den Desktop speichern

*Optionen > Desktop speichern* behält die geöffneten Fenster: jeden Dateimanager mit den Verzeichnissen, Ansichten
und der Sortierung seiner Panels, jeden Editor auf seiner Datei und Stelle, jeden Betrachter auf seiner Datei und
Stelle, jede Tabelle auf ihrem Datensatz, das Baumfenster, das Fenster Datenträger, den Rechner, den Kalender und
wo jedes Fenster steht. *Optionen > Desktop laden* schließt die jetzt geöffneten Fenster und stellt die
gespeicherten wieder her; das aktive Panel bleibt in dem Verzeichnis, in dem es jetzt ist, es sei denn,
*Verzeichnis merken* ist auf der Seite [Start](settings.md#start) der Einstellungen angekreuzt. Ist dort
*Desktop autom. speichern* angekreuzt, wird der Desktop beim Beenden gespeichert und beim nächsten Start
wiederhergestellt; auf der [Befehlszeile](command-line.md) angegebene Verzeichnisse haben Vorrang vor den
gespeicherten.

## Fensterliste

`Alt+0` oder *Fenster > Liste* listet die geöffneten Fenster auf, das vordere zuerst.

![Der Dialog Fensterverwaltung mit vier Fenstern: ein Editor, ein Betrachter, der Rechner und der Dateimanager](shots/window-list.svg)

- *OK* oder `Enter` geht zum Fenster unter dem Cursor.
- Eine Ziffer geht direkt zum Fenster mit dieser Nummer.
- *Schließen* schließt das Fenster unter dem Cursor. Die Liste bleibt offen, sodass Sie mehrere schließen können.
- *Abbrechen* lässt alles, wie es ist.

## Befehlspalette

`Alt+Shift+P` oder *Befehlspalette* im Menü `≡` listet jeden Befehl auf, der dort gilt, wo Sie sind: die Einträge
der Menüs, darunter die des aktiven Fensters, und die Befehle, die nur eine Taste ausführt. Jeder wird mit seiner
Taste angezeigt, und einer, der gerade nicht ausgeführt werden kann, ist ausgegraut.

![Die Befehlspalette mit eingetipptem 'copy' und den drei passenden Befehlen](shots/command-palette.svg)

Tippen Sie einige Buchstaben eines Befehls in ihrer Reihenfolge ein, um die Liste einzugrenzen. `Enter` führt den
Befehl unter dem Cursor aus, und `Esc` schließt die Liste.
