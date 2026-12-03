# Der Editor

`F4` öffnet die Datei unter dem Cursor im Editor. Jeder Befehl steht auch im Menü *Editor*, das in der Menüleiste
steht, solange ein Editor offen ist.

![Der Editor mit einer Python-Datei: der Text eingefärbt, und Zeile, Spalte, Zeilenende und Kodierung am unteren Rahmen](shots/editor.svg)

## Tasten

| Taste | Was sie tut |
|---|---|
| `F2` | Speichern |
| `Shift+F2` | Unter einem anderen Namen speichern |
| `Ctrl+F4` | Den Editor schließen; wurde der Text geändert, fragt er vorher |
| `Alt+Backspace` | Rückgängig |
| `Alt+Shift+Backspace` | Wiederholen |
| `Ctrl+Y` | Die Zeile löschen |
| `Ctrl+Backspace` | Das Wort links löschen |
| `Ctrl+N` | Eine Zeile einfügen |
| `F7`, `Ctrl+F7` | [Suchen und Ersetzen](#suchen-und-ersetzen) |
| `Alt+G` | [Zu einer Zeile gehen](#zu-einer-zeile-gehen) |
| `Alt+PgUp` | Die zuvor bearbeiteten Dateien auflisten |

## Eine Datei öffnen

| Taste oder Eintrag | Was sie öffnet |
|---|---|
| `F4` | Die Datei unter dem Cursor |
| `Alt+F4`, `Ctrl+K`, *Datei > Bearb. > Alternativ bearbeiten* | Die Datei unter dem Cursor im anderen Editor: siehe unten |
| `Shift+F4`, *Datei > Bearb. > Neue Datei bearbeiten* | Eine Datei, die Sie in einem [Dateidialog](dialogs.md#eine-datei-wählen) angeben. Ein Name, den es noch nicht gibt, wird beim Speichern angelegt |
| *Datei > Bearb. > Öffnen...* | Eine Datei, die Sie in einem Dateidialog wählen, ganz ohne Dateimanager. Ein Name, den es noch nicht gibt, wird beim Speichern angelegt |
| `Alt+PgUp` | Eine Datei aus der Liste der zuvor bearbeiteten Dateien |

`F4` verwendet den Editor von Navigator, *Alternativ bearbeiten* ein anderes Programm: das, das `editors.ini` für
die Datei nennt ([Dateizuordnungen](user-menu.md#dateizuordnungen)), sonst eine Liste der im Terminal installierten
Editoren, etwa `vim` oder `nano`; der gewählte läuft in einem eigenen Fenster. Ist *Interner Editor* auf der Seite
[System](settings.md#system) der Einstellungen nicht angekreuzt, tauschen die beiden Tasten die Rollen: `F4` startet
das Programm aus `editors.ini`, sonst `$EDITOR`, und *Alternativ bearbeiten* verwendet den Editor von Navigator.
`Ctrl+K` gibt es, weil viele Fenstermanager das Terminal bei `Alt+F4` schließen.

`F4` auf einem Verzeichnis öffnet seine [Dateiattribute](file-operations.md#dateiattribute).

Eine Datei, die schon einmal bearbeitet wurde, öffnet sich dort, wo Sie aufgehört haben.

## Blöcke und die Zwischenablage

Halten Sie `Shift` gedrückt, während Sie den Cursor bewegen, oder ziehen Sie mit der Maus, um einen Block zu
markieren.

| Taste | Was sie tut |
|---|---|
| `Ctrl+Ins`, `Ctrl+C` | Den Block kopieren |
| `Shift+Del`, `Ctrl+X` | Den Block ausschneiden |
| `Shift+Ins`, `Ctrl+V` | Einfügen |
| `Ctrl+Del` | Den Block löschen |
| `Alt+Shift+I`, `Alt+Shift+O` | Den Block einrücken und ausrücken |
| `Alt+Shift+U`, `Alt+Shift+L` | Den Block in Groß-, in Kleinbuchstaben setzen |
| `Alt+T` | Die Zeilen des Blocks sortieren |
| `Alt+H` | Den Block aus- oder einblenden |

[Kopieren und Einfügen](clipboard.md) erklärt, welche der Tasten zum Kopieren und Einfügen in welchem Terminal
funktionieren.

Das Untermenü *Optionen* schaltet das Verhalten dieses Fensters um, etwa automatisches Einrücken, Zeilennummern und
Syntaxhervorhebung. Womit ein neuer Editor beginnt, wird auf der Seite [Editor/Betrachter](settings.md#editorbetrachter)
der Einstellungen festgelegt.

## Suchen und Ersetzen

`F7` sucht Text und `Ctrl+F7` ersetzt ihn. `Shift+F7` wiederholt die letzte Suche, samt Ersetzung.

Der Dialog öffnet sich mit einer Vermutung, wonach Sie suchen: dem markierten Text, wenn er in einer Zeile steht,
sonst dem Wort unter dem Cursor.

![Der Dialog Ersetzen des Editors: der Suchtext, der neue Text, Optionen, Richtung, Bereich und Start](shots/editor-replace.svg)

- *Suchtext* ist der Text, nach dem gesucht wird. `Down` in der Zeile öffnet den Verlauf früherer Suchen.
- *Neuer Text* ist beim Ersetzen das, was an seine Stelle tritt.

### Optionen

- *Groß/Klein beachten* unterscheidet Groß- von Kleinbuchstaben.
- *Nur ganze Wörter* überspringt einen Treffer, der Teil eines längeren Wortes ist.
- *Rückfrage beim Ersetzen* fragt vor jeder Ersetzung: *Ja*, *Nein*, *Alle* für diese und jede weitere, oder
  *Abbrechen*.

### Wo gesucht wird

- *Richtung*: *Vorwärts* zum Ende des Textes hin, oder *Rückwärts* zu seinem Anfang hin.
- *Bereich*: *Global* durchsucht den ganzen Text, *Markierter Text* nur den markierten Block.
- *Start*: *Ab Beginn* beginnt am Anfang des Bereichs, *Ab Cursor* am Cursor.

### Ersetzen

*OK* ersetzt den ersten Treffer. *Alle ersetzen* ersetzt jeden und sagt, wie viele ersetzt wurden. Jede Ersetzung
lässt sich einzeln rückgängig machen.

### Die Suchleiste

`Ctrl+F` und `Ctrl+R` öffnen statt eines Dialogs eine Leiste im Editorfenster. Sie sucht schon beim Tippen, hebt
jeden Treffer auf dem Bildschirm hervor und kann mit regulären Ausdrücken suchen.

## Zu einer Zeile gehen

![Der Dialog Gehe zu Zeile mit 120, der zuletzt eingegebenen Zahl, in seiner Zeile](shots/go-to-line.svg)

`Alt+G` fragt nach einer Zeilennummer und setzt den Cursor in diese Zeile. Die Zeilen werden ab 1 gezählt. Der
Dialog öffnet sich mit der zuletzt eingegebenen Zahl.

## Ränder

![Der Dialog Ränder: linker Rand 0, rechter Rand 72 und Absatzeinzug 4](shots/margins.svg)

*Editor > Absatz > Ränder* legt die drei Zahlen fest, zwischen denen die Absatzformatierung arbeitet. Sie gelten nur
für dieses Editorfenster; die Anfangswerte kommen aus den Editor-Einstellungen.

- *Linker Rand* ist die Spalte, in der jede Zeile beginnt.
- *Rechter Rand* ist die letzte Spalte, die eine Zeile erreichen darf.
- *Absatz* ist die Spalte, in der die erste Zeile eines Absatzes beginnt.

Um einen Absatz zu formatieren, markieren Sie ihn als Block und drücken `Alt+J`, um ihn im Blocksatz auszurichten,
`Alt+L`, um ihn am linken Rand auszurichten, `Alt+R` am rechten, oder `Alt+C`, um ihn zu zentrieren. Der ganze
Block wird als ein Absatz behandelt.

## Syntaxhervorhebung

Der Editor und der Betrachter färben den Text eines Programms, einer Webseite, einer Konfigurationsdatei und vieler
anderer danach ein, was jeder Teil ist. Welche Einfärbung eine Datei erhält, entscheidet ihr Name in
`highlight.ini`, und bei einem Skript ohne bekannte Endung seine erste Zeile, etwa `#!/bin/sh`: *Optionen >
Hervorhebungsdatei bearbeiten* öffnet diese Datei im Editor.

```ini
[*.conf]
lexer = ini

[*.txt]
lexer = none
autowrap = on
right_margin = 72
```

- Jeder Abschnitt ist eine [Dateimaske](panels.md#dateimasken). Der erste Abschnitt, der auf die Datei passt und einen
  `lexer` nennt, wählt die Sprache; eine Datei, die kein Abschnitt erfasst, überlässt das Raten Pygments.
- `lexer` nennt die Sprache so, wie Pygments sie nennt (`python3 -m pygments -L lexers` listet sie auf). `none`
  färbt nichts ein; `auto` lässt Pygments anhand des Namens und des Inhalts raten.
- Ein Abschnitt kann für diese Dateien auch die Optionen des Editors setzen, unter den Namen, die sie im Abschnitt
  `[editor]` von `navigator.ini` haben: `auto_indent`, `insert_tabs`, `line_numbers`, `soft_wrap`, `autowrap`,
  `right_margin`, `line_ending` und weitere. Jede kommt aus dem ersten passenden Abschnitt, der sie setzt. Die
  Kommentare der Datei selbst listen sie alle auf. Eine schon einmal bearbeitete Datei behält die Optionen, mit
  denen sie verlassen wurde.

Für ein einzelnes Fenster wählt *Editor > Dateityp* (`Ctrl+Shift+H`) eine andere Sprache, und *Editor > Optionen >
Syntaxhervorhebung* schaltet die Einfärbung aus und ein. Die Farben sind die des Themas.

## Geteilte Vorschau

*Editor > Optionen > Geteilte Vorschau* (`Ctrl+Shift+P`, oder `‖` am unteren Rahmen) zeigt eine Markdown- oder
HTML-Datei rechts neben ihrem Text gerendert, so wie die [Markup-Ansicht](viewer.md#was-er-besonders-darstellt) von
`F3` sie zeigt, und hält sie beim Tippen auf dem neuesten Stand. Die gerenderte Seite folgt dem Text: Oben steht der
Teil, in dem die erste sichtbare Zeile des Textes liegt. Ziehen Sie die Linie zwischen beiden, um eine Seite breiter
zu machen; ein Doppelklick teilt sie wieder gleichmäßig. Für andere Dateien ist der Eintrag ausgegraut. Eine Datei
öffnet sich wieder mit der Teilung, wie Sie sie verlassen haben.

![Der Editor mit einer Markdown-Datei: links der Text, rechts dieselben Notizen gerendert](shots/editor-preview.svg)

## Sprachserver

Ein Sprachserver ist ein Programm, das eine Sprache versteht -- Python, C, Rust, Go, TypeScript und andere -- und
sagt, was an einem Text falsch ist, während er geschrieben wird. Ist *Editor > Optionen > Sprachserver* an, öffnet
der Editor den Text auf dem Server für seine Dateiart, schickt ihm, was Sie tippen, und unterstreicht, was der
Server meldet. Bei eingeschalteten *Zeilennummern* zeigt ein Zeichen neben der Nummer die Zeile an: einen Fehler,
eine Warnung oder einen Hinweis.

Der Server kennt auch die Namen im Text: wo jeder definiert ist, wo er verwendet wird und was er ist.

| Taste | Was sie tut |
|---|---|
| `Alt+Down` | Zum nächsten Problem gehen, nach dem letzten wieder zum ersten; seine Meldung wird im Vorbeigehen angezeigt |
| `Alt+Up` | Zum vorigen gehen |
| `F12` | Dorthin gehen, wo der Name am Cursor definiert ist, und seine Datei öffnen, wenn es eine andere ist -- in einem Projekt in einem Reiter des Projektfensters; mehrere Stellen werden in einem Dialog angeboten |
| `Shift+F12` | Jede Stelle, an der der Name am Cursor verwendet wird, in einem Dialog; wählen Sie eine, um dorthin zu gehen |
| `Ctrl+Alt+Left` | Dorthin zurückgehen, von wo das letzte `F12` oder die letzte Verwendung aufgerufen wurde; erneut für die davor |
| `Ctrl+Shift+I` | Was der Server über den Namen am Cursor sagt -- seinen Typ, seine Dokumentation -- daneben, bis zur nächsten Taste |
| `Ctrl+Space` | Die Namen, die am Cursor stehen können, in einem Dialog darunter; Tippen grenzt die Liste ein, `Enter` setzt den gewählten an die Stelle des begonnenen Namens. Ein einzelner wird sofort eingesetzt |
| `Ctrl+Shift+Space` | Der Aufruf, in dem der Cursor steht: seine Parameter, der gerade getippte hervorgehoben |
| `Ctrl+Alt+L` | Den Text so anordnen, wie der Server es tut: Einrückungen, Leerzeichen, Zeilenumbrüche. Mit markiertem Block nur dessen Zeilen, wenn der Server das kann |
| `Shift+F6` | Den Namen am Cursor umbenennen: Es wird nach dem neuen Namen gefragt, dann wird er überall geändert, wo er verwendet wird |
| `Alt+Enter` | Was der Server hier anbietet -- das Problem unter dem Cursor beheben, die Importe aufräumen -- in einem Dialog; wählen Sie eins, um es auszuführen |

Was diese Befehle ändern, wird im Editor geändert, nie direkt auf der Festplatte: Eine betroffene Datei, die nicht
offen ist, wird in einem eigenen Fenster geöffnet, der Text geändert und ungespeichert gelassen, damit Sie ihn
ansehen und speichern können -- oder es dort rückgängig machen, ein Schritt je Datei. Eine Vervollständigung, die
einen Import braucht, bringt ihn mit, im selben Rückgängig-Schritt.

Manches kommt beim Tippen von selbst: Nach einem `.` öffnet sich der Dialog mit den Namen, und nach einer `(` werden
die Parameter des Aufrufs neben dem Cursor angezeigt und folgen Ihnen von einem zum nächsten, während Sie die Kommas
tippen -- welche Zeichen das auslösen, entscheidet der Server.

Alle stehen in *Editor > Sprachserver* und, mit einem Rechtsklick in den Text, in *Sprachserver-Werkzeuge*, zusammen
mit *Probleme...* (`Ctrl+Alt+P`), das jedes Problem in einem Dialog zur Auswahl auflistet. Ruht die Maus auf einem
unterstrichenen Wort, wird dessen Meldung ebenfalls angezeigt. `Ctrl+Shift+I` und `Ctrl+Shift+Space` erreichen
Navigator nur in einem Terminal, das das kitty-Tastaturprotokoll spricht; anderswo verwenden Sie das Menü.

Für einen neuen Editor ist die Option aus; *Sprachserver* in *Optionen > Konfiguration > Editor/Betrachter*
schaltet sie für jeden ein. Welcher Server für welche Datei läuft, steht in `lsp.ini` neben `navigator.ini`, die
*Optionen > Sprachserverdatei bearbeiten* öffnet:

```ini
[*.py;*.pyi]
command = pylsp
language = python
roots = pyproject.toml;setup.py;.git
```

- Jeder Abschnitt ist eine [Dateimaske](panels.md#dateimasken); der erste, der auf die Datei passt, wählt den Server.
- `command` ist die Befehlszeile des Servers. Leer oder `none` bedeutet: kein Server für diese Dateien.
- `language` ist der Name der Sprache, wie Server ihn kennen.
- `roots` nennt die Dateien oder Ordner, die den obersten Ordner eines Projekts kennzeichnen, gesucht vom Ordner der
  Datei aufwärts. Ein Server wird je Projekt einmal gestartet, von jeder Datei darin geteilt und eine Minute nach dem
  Schließen seiner letzten Datei beendet.

Die Datei führt die üblichen Server auf: `pylsp`, `clangd`, `rust-analyzer`, `gopls`, `typescript-language-server`,
`bash-language-server`, `lua-language-server` und `jdtls`. Sie gehören nicht zu Navigator: Installieren Sie die, die
Sie möchten. Ein nicht installierter wird einmal gemeldet, wenn eine Datei ihn zum ersten Mal anfordert. Nur Dateien
auf der Festplatte werden auf einem Server geöffnet; eine Datei auf einem entfernten Laufwerk oder in einem Archiv
wird wie bisher bearbeitet.

## Projekte

![Ein Projekt: links der Baum seines Ordners, zwei Dateien in Reitern, und der Text der zweiten](shots/project.svg)

*Datei > Projekte > Öffnen...* wählt einen Ordner aus einem [Baum](trees.md#verzeichnis-wechseln) und öffnet ihn als
Projekt: ein Editorfenster mit den Dateien des Ordners in einem Baum links und einem Reiter für jede offene Datei
über dem Text. Der Ordner kann auf der Festplatte liegen oder überall, wohin ein Panel reicht, etwa auf einem
SFTP-Server, in einem Archiv oder in einem Container; eine Datei von einem anderen Laufwerk wird geholt und beim
Speichern zurückgelegt, wie es `F4` dort tut.

| Taste oder Maus | Was sie tut |
|---|---|
| `Enter` oder ein Doppelklick auf eine Datei im Baum | Sie in einem Reiter öffnen oder ihren Reiter nach vorn holen |
| `Enter` auf einem Verzeichnis, `+`, `-` | Den Zweig öffnen oder schließen |
| `Alt+F1` | Zwischen Baum und Text wechseln |
| `Ctrl+Tab`, `Ctrl+Shift+Tab` | Der nächste Reiter, der vorige |
| Ein Klick auf einen Reiter | Seine Datei zeigen |
| Ein Klick auf das `×` eines Reiters | Ihn schließen; wurde der Text geändert, wird vorher gefragt |
| Einen Reiter ziehen | Ihn in der Leiste verschieben |
| Ein Rechtsklick auf einen Reiter | *Schließen*, *Alle schließen*, *Alle bis auf diesen schließen* |
| Die Linie zwischen Baum und Text ziehen | Den Baum breiter oder schmaler machen; ein Doppelklick stellt ihn zurück |
| `Ctrl+R`, `Ctrl+H` im Baum | Den Baum neu einlesen; Punktdateien zeigen oder verbergen |

Jeder Reiter behält seinen eigenen Cursor, Block, seine Marken und sein Rückgängig, und `F2`, die Suche und das Menü
*Editor* wirken auf den gezeigten Reiter. `Ctrl+F2` speichert jeden geänderten Reiter. Beim Schließen des Fensters
wird nacheinander zu jeder geänderten Datei gefragt.

*Datei > Projekte > Liste...* listet die zuvor geöffneten Projekte auf, die neuesten zuerst, so wie die Liste der
zuvor bearbeiteten Dateien (`Space` heftet eins an, `Delete` vergisst es). Ein Projekt öffnet sich wieder so, wie
Sie es verlassen haben: seine Reiter, der gezeigte, die Stelle in jeder Datei, die Breite des Baums und seine
offenen Zweige. Die fünf zuletzt geöffneten Projekte stehen außerdem am Ende des Menüs *Projekte* selbst, nummeriert
von `1` bis `5`.
