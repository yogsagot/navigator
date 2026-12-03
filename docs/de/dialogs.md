# Dialogfelder

Ein Dialogfeld behält die Tastatur, bis Sie es schließen.

## Tasten in einem Dialogfeld

| Taste | Wirkung |
|---|---|
| `Tab`, `Shift+Tab` | Zum nächsten oder vorigen Steuerelement gehen |
| `Alt` und ein hervorgehobener Buchstabe | Zum Steuerelement mit diesem Buchstaben gehen |
| `Enter` | Die Standardschaltfläche drücken, die mit Pfeilen markierte |
| `Esc` | Den Dialog schließen, ohne etwas zu tun |
| `Space` | Ein Kontrollkästchen ankreuzen oder ein Optionsfeld wählen |
| `Down` auf einer Zeile mit einem `↓` daneben | Den Verlauf der Zeile öffnen |
| `F1` | Die Hilfe zu diesem Dialog zeigen |

In einer Verlaufsliste übernimmt `Enter` einen Eintrag, und `Del` vergisst ihn.

## Eine Datei wählen

Mehrere Befehle fragen mit demselben Dialog nach einer Datei: der Name auf einer Zeile und darunter die Dateien und
Verzeichnisse des Ortes, der gerade angesehen wird.

![Der Dialog Datei öffnen: eine Zeile für den Namen, links die Verzeichnisse, rechts die Dateien](shots/file-dialog.svg)

- *Name* ist der Name der Datei. Sie können einen ganzen Pfad eintippen. Ein Name mit `*` oder `?` oder der Name
  eines Verzeichnisses listet diese Dateien auf, statt eine zu wählen.
- *Dateien* listet die passenden Dateien auf. Wenn Sie dort Buchstaben tippen, wird ein Name gefunden, der damit
  beginnt.
- *Verzeichnisse* listet die Verzeichnisse auf; `Enter` auf einem geht hinein.
- Der Bereich unten zeigt den Pfad sowie Größe und Datum der Datei unter dem Cursor.
- *OK* oder `Enter` auf einer Datei wählt sie.

`Left` und `Right` wechseln zwischen den Listen und den Schaltflächen.
