# Projekte

![Ein Projekt: links der Baum seines Ordners, zwei Dateien in Reitern, und der Text der zweiten](shots/project.svg)

*Datei > Projekte > Öffnen...* wählt einen Ordner aus einem [Baum](../trees.md#verzeichnis-wechseln) und öffnet ihn als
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
