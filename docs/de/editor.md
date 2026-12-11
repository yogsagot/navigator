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
