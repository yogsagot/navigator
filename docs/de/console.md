# Die Befehlszeile und die Konsole

Unter den Panels liegt eine Befehlszeile, und hinter den Fenstern liegt eine Konsole: ein Terminal, in dem Ihre
Shell läuft.

## Die Befehlszeile

Alles, was Sie tippen, während ein Panel die Tastatur hat, geht an die Befehlszeile. `Enter` führt es in der Shell
aus, im Verzeichnis des aktiven Panels, und die Ausgabe erscheint in der Konsole.

![Die Befehlszeile mit der Eingabe 'cat s' und der Liste der zwei Namen, die sie vervollständigen](shots/completion.svg)

| Taste | Wirkung |
|---|---|
| `Enter` | Den Befehl ausführen |
| `Ctrl+Enter` | Den Namen der Datei unter dem Cursor in die Zeile setzen |
| `Ctrl+E`, `Ctrl+X` | Den vorigen und den nächsten Befehl zurückholen |
| `Tab` | Das gerade getippte Wort vervollständigen, wenn die Zeile Text enthält |
| `Esc` | Die Zeile leeren |

Solange die Zeile Text enthält, bearbeiten `Left`, `Right`, `Home` und `End` sie. `Enter` auf einem Programm in
einem Panel führt es aus.

Nach einem Befehl lesen die Panels ihre Verzeichnisse neu ein, und das aktive Panel folgt der Shell, wenn der Befehl
das Verzeichnis gewechselt hat.

## Die Konsole

`Ctrl+O` blendet die Fenster aus und zeigt die Konsole; `Ctrl+O` holt sie erneut zurück. Solange die Fenster
ausgeblendet sind, gehen die Tasten an die Shell oder an das Programm, das darin läuft.

![Die Konsole: zwei an der Eingabeaufforderung der Shell getippte Befehle, ls -l und git status --short, mit ihrer Ausgabe, und unten die Befehlszeile](shots/console.svg)

`Shift+PgUp` und `Shift+PgDn` blättern zurück durch das, was die Konsole gezeigt hat, und `Shift+Up` und
`Shift+Down` blättern zeilenweise.

Während ein Programm in der Konsole läuft, erhält es jede Taste, `F1` und `F10` eingeschlossen; verlassen Sie das
Programm zuerst auf seine eigene Weise.

## Ein Befehl in einem Fenster

Ein Befehl kann statt in der Konsole in einem eigenen Fenster neben den Panels laufen. Beginnen Sie die
Befehlszeile mit `&`, oder drücken Sie `Shift+Enter` statt `Enter`.

![Eine Remote-Shell in einem Fenster mit dem Titel ssh backup@files.example.org: die Begrüßung des Servers und ein df-Befehl mit seiner Ausgabe](shots/command-window.svg)

Das Programm im Fenster erhält jede Taste außer denen, die ein anderes Fenster nach vorn holen. Wenn es endet,
behält das Fenster seine Ausgabe, und sein Titel sagt, wie es endete; `Esc` oder `Enter` schließt es. Wird das
Fenster geschlossen, während das Programm läuft, wird das Programm beendet.

*Extras > Remote-Shell* öffnet in einem solchen Fenster eine Shell auf einem Server, in einem Container oder auf
einem Gerät.

## Einen Befehl ausführen

*Datei > Befehl ausführen* fragt in einer Zeile, die den Verlauf der Befehlszeile teilt, nach einem Befehl.

- *In einem Fenster* führt ihn in einem eigenen Fenster aus, nicht in der Konsole.
- *Groß* öffnet dieses Fenster über den ganzen Desktop.
- *Modal* hält die Tastatur in diesem Fenster, bis es geschlossen wird.

## Befehlsverlauf

`Alt+F8` oder *Extras > Befehlsverlauf* listet die Befehle auf, die Sie getippt haben, den neuesten zuletzt.

![Der Dialog Befehlsverlauf: sechs Befehle, der erste als behalten markiert, und die Schaltflächen Ausführen, Einfügen, Bearb., Entfernen und Abbrechen](shots/command-history.svg)

- *Ausführen* oder `Enter` führt den Befehl unter dem Cursor aus.
- *Einfügen* setzt ihn in die Befehlszeile, ohne ihn auszuführen.
- *Bearb.* ändert ihn in einem Dialog; der geänderte Befehl wird zum neuesten.
- *Entfernen* oder `Del` entfernt ihn aus dem Verlauf.

Was Sie in der Liste tippen, geht in die Zeile *Filter* darüber, und die Liste zeigt nur die Befehle, die den Text
enthalten, ohne Rücksicht auf Groß- und Kleinschreibung; `Esc` leert sie, und das *X* daneben ebenfalls.

*Extras > Unscharfe Verlaufssuche*, `Alt+Shift+F8`, durchsucht die hier und in der Shell getippten Befehle mit `fzf`.

## Dateiverläufe

`Alt+PgDn` listet die zuvor angesehenen Dateien auf und `Alt+PgUp` die zuvor bearbeiteten; im Menü *Extras* heißen
sie *Ansichtsverlauf* und *Editierverlauf*. *Öffnen* öffnet die Datei unter dem Cursor erneut, und *Eintrag
löschen* entfernt sie aus der Liste.
