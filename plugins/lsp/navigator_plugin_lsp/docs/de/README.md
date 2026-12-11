# Sprachserver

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
| `F12` | Dorthin gehen, wo der Name am Cursor definiert ist, und seine Datei öffnen, wenn es eine andere ist -- in einem Projekt (Plugin *projects*) in einem Reiter des Projektfensters; mehrere Stellen werden in einem Dialog angeboten |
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

Für einen neuen Editor ist die Option aus; *Sprachserver* in *Optionen > Einstellungen > Sprachserver*
schaltet sie für jeden ein. Welcher Server für welche Datei läuft, steht in `lsp.ini` neben `navigator.ini`, die
*Optionen > Sprachserverdatei bearbeiten* öffnet:

```ini
[*.py;*.pyi]
command = pylsp
language = python
roots = pyproject.toml;setup.py;.git
```

- Jeder Abschnitt ist eine [Dateimaske](../panels.md#dateimasken); der erste, der auf die Datei passt, wählt den Server.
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
