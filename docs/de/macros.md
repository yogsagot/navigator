# Makros

Navigator kennt zwei Arten von Makros: Tasten, die Sie aufzeichnen und überall abspielen, und Makros, die für den
Editor in einer Datei geschrieben sind.

## Tastenmakros

Ein Tastenmakro ist eine Aufzeichnung dessen, was Sie tippen. Es gibt neun davon, nummeriert von 1 bis 9, und sie
bleiben von einer Sitzung zur nächsten erhalten.

| Taste | Was sie tut |
|---|---|
| `Ctrl+J` `R` `1` bis `9` | Die Aufzeichnung in dieses Makro beginnen |
| `Ctrl+J` `R` und eine beliebige Ziffer während der Aufzeichnung | Die Aufzeichnung beenden |
| `Ctrl+J` `1` bis `9` | Dieses Makro abspielen |

Drücken Sie die Tasten nacheinander: `Ctrl+J`, dann `R`, dann die Ziffer. Während ein Makro aufgezeichnet wird,
steht `>MACRO<` neben der Uhr.

Aufgezeichnet wird alles, was Sie tippen, und auch, was Sie einfügen, in jedem Fenster und jedem Dialogfeld. Die
Aufzeichnung kann nicht begonnen oder beendet werden, während ein Dialogfeld offen ist. Öffnen Sie den Dialog also
nach dem Beginnen und schließen Sie ihn vor dem Beenden.

Während in der Konsole oder in einem Befehlsfenster ein Programm läuft, geht `Ctrl+J` an das Programm.

## Editor-Makros

Ein Editor-Makro ist eine Liste von Editorbefehlen mit einem Namen. `Ctrl+J` `0` im [Editor](editor.md) listet die
Makros für die bearbeitete Datei auf und spielt das gewählte ab.

Die Makros stehen in `macros.ini`, die *Optionen > Konfiguration > Makrodatei bearbeiten* öffnet. Ein Abschnitt
nennt die Dateien, für die seine Makros gelten, mit Masken, die durch `;` getrennt sind. Der Abschnitt `[*]` gilt
für jede Datei.

```ini
[*]
MACRO Date and time
  InsertDate
  PRINT ' '
  InsertTime
ENDMACRO

[*.c;*.h]
MACRO Block
  PRINT '{'^M'}'
  MoveUp
ENDMACRO
```

Jede Zeile eines Makros ist eine der folgenden:

| Zeile | Was sie tut |
|---|---|
| `PRINT 'text', n` | Tippt den Text, `n`-mal; `n` darf fehlen |
| `GOTOXY x, y` | Setzt den Cursor in Spalte `x` der Zeile `y`, beide ab 0 gezählt |
| `GOTOX x`, `GOTOY y` | Geht nur zur Spalte oder nur zur Zeile |
| `MARK n`, `GOTO n` | Setzt die Marke `n`, von 1 bis 9, oder geht zu ihr |
| `Command, n` | Führt einen Editorbefehl aus, `n`-mal |

In `PRINT` wird Text in einfache Anführungszeichen gesetzt, und `''` darin ist ein Anführungszeichen. Außerhalb der
Anführungszeichen ist `^M` ein Steuerzeichen, hier `Enter`, und `#13` ein Zeichen, das durch seinen Code angegeben
wird.

Ein Befehl wird mit dem Namen geschrieben, den DOS Navigator für ihn hat, etwa `WordLeft`, `MoveUp` oder `DelChar`,
oder mit seinem Namen in `keybindings.ini`, etwa `word_left`. Ein unbekannter Name wird übergangen, und Sie erfahren,
welcher.

Eine Zeile, die mit `;` beginnt, ist ein Kommentar.
