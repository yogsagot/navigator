# Das Benutzermenü und die Dateizuordnungen

## Das Benutzermenü

`F2` öffnet ein Menü mit Ihren eigenen Befehlen. Navigator sucht im Verzeichnis des Panels und in jedem Verzeichnis
darüber nach einer Datei namens `.navigator-menu.ini`; das ist das *lokale* Menü. Gibt es keine, verwendet es das
*globale*, `menu.ini` im Konfigurationsverzeichnis von Navigator.

![Das Benutzermenü, das Navigator mitbringt: vier Befehle und fünf Untermenüs](shots/user-menu.svg)

Im Menü wechselt `F2` zwischen dem lokalen und dem globalen Menü, und `F4` öffnet das angezeigte im Editor.
*Optionen > Globales Benutzermenü* und *Lokales Benutzermenü* bearbeiten sie ebenfalls.

### Ein Menü schreiben

```ini
# A comment
~S~how the file = less !.!

[Archive]
~P~ack this file = tar czf !.tar.gz !.!
-
~L~ist = tar tf !.!
```

- `Caption = command` ist ein Eintrag. Eingerückte Zeilen darunter sind weitere Befehle für denselben Eintrag.
- `[Name]` beginnt ein Untermenü, und `[Name/Inner]` eines darin.
- Eine Zeile, die nur `-` enthält, ist ein Trennstrich.
- `~` vor einem Buchstaben macht ihn zur Kurztaste des Eintrags. Eine Beschriftung, die mit `F1` bis `F12` und
  einem Leerzeichen beginnt, wird mit dieser Taste gewählt.

Diese Zeichen stehen für die Datei unter dem Cursor im aktiven Panel:

| Sie schreiben | Daraus wird |
|---|---|
| `!` | Der Name ohne seine Endung |
| `.!` | Die Endung, mit ihrem Punkt |
| `!.!` | Der ganze Name |
| `!\` | Das Verzeichnis, mit `/` am Ende |
| `!/` | Das Verzeichnis, ohne das abschließende `/` |
| `!!` | Ein `!` |

Dieselben mit `$` statt `!` stehen für die Datei im anderen Panel; schreiben Sie also `$$` für ein eigenes `$`.
`%1` ist eine Datei, die die markierten Namen des aktiven Panels auflistet, und `%2` die des anderen Panels.

`%3` bis `%9` sind Wörter, nach denen Sie gefragt werden, wenn der Eintrag ausgeführt wird. Eine Zeile `<Title`
gibt der Frage einen Titel, und `<=text` setzt eine Antwort als Ausgangspunkt ein.

Namen werden für die Shell in Anführungszeichen gesetzt, wo sie es brauchen; setzen Sie also keine Anführungszeichen
um sie. Die Befehle laufen in der Shell der Konsole, als hätten Sie sie getippt.

## Dateizuordnungen

Fünf weitere Dateien im Konfigurationsverzeichnis legen fest, wie jede Art von Datei behandelt wird. Jede hat einen
Abschnitt je Dateimaske.

| Datei | Was sie festlegt | Bearbeitet über |
|---|---|---|
| `extensions.ini` | Was `Enter` für eine Datei ausführt | *Optionen > Erweiterungsdatei bearbeiten* |
| `viewers.ini` | Was `F3` anstelle des Betrachters ausführt | *Optionen > Betrachter* |
| `editors.ini` | Was `F4` anstelle des Editors ausführt | *Optionen > Editoren* |
| `quickrun.ini` | Was `Ctrl+Shift+F1` bis `Ctrl+Shift+F10` ausführen | *Optionen > Schnellstart-Datei bearbeiten* |
| `highlight.ini` | Wie der Editor und der Betrachter eine Datei einfärben, und die Optionen des Editors dafür | *Optionen > Hervorhebungsdatei bearbeiten* |

`Alt+F3` verwendet immer den eigenen Betrachter von Navigator. `Alt+F4` verwendet das Programm aus `editors.ini`,
während `F4` den Editor von Navigator verwendet, und umgekehrt; siehe [den Editor](editor.md#eine-datei-öffnen). Jede
Datei wird beim ersten Start von Navigator mit Beispielen geschrieben. `highlight.ini` wird unter
[Syntaxhervorhebung](editor.md#syntaxhervorhebung) beschrieben.
