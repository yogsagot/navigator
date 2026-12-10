# Extras

## Die Umgebung bearbeiten

*Extras > Umgebung bearbeiten* zeigt die Umgebungsvariablen, die Programme erhalten, die aus Navigator gestartet
werden, und lässt Sie sie ändern.

![Der Dialog Umgebungsvariablen bearbeiten: die Variablen in einer Liste und der Wert derjenigen unter dem Cursor](shots/environment.svg)

- *Variablen* listet die Namen auf. Der Wert derjenigen unter dem Cursor steht in der Zeile *Wert*, wo Sie ihn
  bearbeiten können.
- *Umbenennen* gibt der Variablen einen anderen Namen.
- *Anhängen* fügt eine neue Variable hinzu.
- *Löschen* entfernt die Variable unter dem Cursor.
- *OK* übernimmt die Änderungen; *Abbrechen* verwirft sie alle.

Die Änderungen erreichen die Programme, die Navigator von da an startet: den externen Betrachter und Editor, die
Befehle des Benutzermenüs und die Shell in der Konsole. Sie gelten, bis Sie Navigator verlassen.

## Systeminformationen

*Extras > Systeminformationen* zeigt, was für ein Rechner es ist: die *Hauptplatine* und den Prozessor, die
*Laufwerke*, den *Speicher* und unter *Sonstiges* das System, seinen Kernel, den Namen des Hosts und wie lange er
schon läuft.

![Der Dialog Systeminformationen: die Hauptplatine, die Festplatten, der Speicher und das System](shots/system-information.svg)

## Kalender

*Extras > Kalender* zeigt einen Monat, mit dem heutigen Tag markiert. Unter den Wochen steht der Tag unter dem
Cursor ausgeschrieben, im Datumsformat der Einstellungen [Land](settings.md#land).

![Das Fenster Kalender mit dem Januar 2026](shots/calendar.svg)

| Taste | Wirkung |
|---|---|
| Pfeiltasten | Von Tag zu Tag gehen |
| `PgUp`, `PgDn` | Der vorige und der nächste Monat |
| `Ctrl+PgUp`, `Ctrl+PgDn` | Das vorige und das nächste Jahr |
| `M`, `Y` | Einen Monat oder ein Jahr aus einer Liste wählen |
| `T` | Zum heutigen Tag gehen; ebenso die Schaltfläche *Zum heutigen Datum* |
| `C` | Zwischen dem anderen Kalender und dem gregorianischen wechseln |
| `Esc` | Den Kalender schließen |

Das Menü *Kalender* enthält dieselben Befehle und zwei weitere. *Kalendersystem* zeigt den Monat in einem anderen
Kalender, etwa dem hebräischen, dem islamischen oder dem persischen. *Kalenderansicht* legt fest, was davon neben
dem gregorianischen Monat gezeigt wird: nur sein Monat, der Tag darin ausgeschrieben unter dem gregorianischen Monat,
sein Monat mit dem gregorianischen Tag ausgeschrieben darunter, oder die beiden Monate nebeneinander.

## Zeichentabelle

`Ctrl+B` oder *Extras > Zeichentabelle* findet ein Zeichen und tippt es dort, wo der Cursor steht.

![Der Dialog Zeichentabelle: links die Blöcke, die Zeichen von Basic Latin und der Name und die Codes des gewählten](shots/character-table.svg)

- *Suchen* findet Zeichen über ihren Namen, etwa `arrow` oder `euro`.
- Die Liste links wählt eine Gruppe von Zeichen, und die Zeile darunter grenzt die Gruppen nach Namen ein.
- Das Raster rechts zeigt die Gruppe. Das Zeichen unter dem Cursor wird unten beschrieben.
- *Einfügen* tippt das Zeichen, und *Kopieren* legt es in die Zwischenablage.

Auf einem Terminal, das auf reine ASCII-Zeichen eingestellt ist, ist die Tabelle die *ASCII-Tabelle* von DOS
Navigator: 256 Zeichen, mit dem Code desjenigen unter dem Cursor dezimal und in Hex.

## SmartPad

`Alt+Q` oder *SmartPad* im Menü `≡` öffnet einen Notizblock, der von einer Sitzung zur nächsten erhalten bleibt. Bei
jedem Öffnen fügt er am Ende eine Zeile mit Datum und Uhrzeit hinzu und setzt den Cursor darunter, sodass sich der
Notizblock wie ein Protokoll liest. Er ist ein [Editor](editor.md)-Fenster und speichert sich selbst, wenn Sie ihn
schließen.

## Das Systemmenü

Das Menü `≡` am linken Ende der Menüleiste enthält, was zu Navigator als Ganzem gehört.

| Eintrag | Wirkung |
|---|---|
| *Über* | Zeigt die Version, die Lizenz und den Autor |
| *Befehlspalette* | Findet jeden [Befehl](windows.md#befehlspalette) über einige seiner Buchstaben |
| *Bildschirm neu zeichnen* | Zeichnet den ganzen Bildschirm neu, über das, was ein anderes Programm darauf hinterlassen hat |
| *Bildschirmschoner* | Startet den Bildschirmschoner sofort |
| *Bildschirmausschnitt*, `Shift+Alt+Ins` | Kopiert ein Rechteck des Bildschirms in die Zwischenablage |
| *Benutzerbildschirm*, `Alt+F5` | Zeigt die [Konsole](console.md#die-konsole), bis eine Taste gedrückt wird |
| *Ausgabefenster*, `Ctrl+O` | Räumt die Fenster weg, um in der Konsole zu tippen, und holt sie zurück |
| *SmartPad*, `Alt+Q` | Öffnet den [Notizblock](#smartpad) |
| *Papierkorb ein/aus* | Zeigt oder verbirgt den Papierkorb, auf den Dateien gezogen werden, um sie zu löschen |
| *Spiel*, `Alt+F9` | Öffnet [das Spiel](game.md) |

`Alt+X` verlässt Navigator. Es fragt vorher; *Nicht mehr fragen* in der Frage oder *Beenden bestätigen* auf der
Seite [Bestätigungen](settings.md#bestätigungen) schaltet die Frage ab.
