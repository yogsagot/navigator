# Git

Das Git-Plugin bringt git in Navigator: den Status jeder Datei und den Zweig in den Panels sowie die git-Werkzeuge von
PyCharm -- die Geschichte eines Repositorys mit seinen Zweigen, ein Fenster zum Vormerken und Committen von Änderungen
und die Zweig-Box. Es arbeitet mit dem Repository, in dem das aktive Panel steht, und ruft den Befehl `git` selbst auf;
es braucht also nur ein installiertes git und sonst nichts.

| Befehl | Taste | Was er öffnet |
|---|---|---|
| `Extras > Plugins > Git > Protokoll` | `Ctrl+Shift+G` | [Das Protokoll](#das-protokoll) |
| `Extras > Plugins > Git > Commit...` | `Alt+Shift+G` | [Das Commit-Fenster](#das-commit-fenster) |
| `Extras > Plugins > Git > Zweige...` | `Ctrl+Shift+B` | [Zweige](#zweige) |

Eine Taste, die schon ein anderes Plugin oder Ihre eigene Tastenbelegung verwendet, bleibt frei;
`Optionen > Konfiguration > Tastenbelegung` listet die Tasten der Fenster unter *Git-Log* und *Git-Commit*. Außerhalb
eines Repositorys sind die Befehle ausgegraut, und das Menü sagt, warum. Das Kontextmenü einer Datei im Panel enthält
(unter *Plugins*) *Git: Verlauf dieser Datei*, das das Protokoll nur dieser Datei öffnet.

## Das Protokoll

Links stehen die Zweige: *Alle Zweige*, der ausgecheckte (*HEAD*), die lokalen, die entfernten nach Remote geordnet,
und die Tags. `Enter` auf einem davon zeigt seine Geschichte.

Rechts stehen die Commits, die neuesten zuerst, jeder mit dem Commit-Graphen, den Zweigen und Tags an ihm, seinem
Betreff, Autor, Datum und kurzen Hash. Eingetipptes geht in die Zeile *Filter* darüber, die die Commits behält, deren
Betreff, Autor oder Hash jedes eingegebene Wort enthält. Das Protokoll liest so viele Commits, wie
`Optionen > Einstellungen > Git` angibt (anfangs 1000).

Unter den Commits stehen der Commit unter dem Cursor (sein Hash, Autor, Datum und die ganze Nachricht) und die Dateien,
die er geändert hat. `Enter` oder `F3` auf einer Datei zeigt sie neben ihrer Fassung vor dem Commit.

| Taste | Was sie tut |
|---|---|
| `Tab`, `Shift+Tab` | Zwischen den Zweigen, den Commits und den Dateien wechseln |
| `Enter` | Auf einem Zweig seine Geschichte zeigen; auf einem Commit zu seinen Dateien gehen; auf einer Datei ihre Änderungen zeigen |
| `F3` | Die Datei unter dem Cursor neben ihrer Fassung vor dem Commit |
| `Ctrl+A` | Die Geschichte aller Zweige |
| `Ctrl+R` | Das Repository neu einlesen |
| `Esc` | Das Fenster schließen |

## Das Commit-Fenster

Die Änderungen im Arbeitsverzeichnis, unter *Konflikte*, *Vorgemerkt*, *Änderungen* und *Nicht verfolgt*, jede Datei
mit dem Buchstaben, den ihr die Panels geben: `M` geändert, `A` hinzugefügt, `D` gelöscht, `R` umbenannt, `?` nicht
verfolgt, `U` im Konflikt. Eine Datei, die sowohl im Vorgemerkten als auch danach geändert wurde, steht zweimal da.

| Taste | Was sie tut |
|---|---|
| `Space`, `Ins` | Die Datei unter dem Cursor vormerken oder, wenn sie vorgemerkt ist, die Vormerkung aufheben; auf der Überschrift einer Gruppe die ganze Gruppe. Eine Datei im Konflikt vorzumerken markiert ihn als gelöst |
| `Gray +`, `Gray -` | Jede Änderung vormerken, alle Vormerkungen aufheben |
| `Enter`, `F3` | Die Datei neben ihrer anderen Fassung: eine vorgemerkte neben der von HEAD, die übrigen neben der vorgemerkten |
| `F4` | Die Datei bearbeiten |
| `Ctrl+Enter` | Committen |
| `Ctrl+R` | Das Arbeitsverzeichnis neu einlesen |

Schreiben Sie die Nachricht in die Zeile *Nachricht* oder die ganze Nachricht mit *Nachricht...* in Navigators Editor:
Speichern Sie sie dort, und das Fenster übernimmt sie. Kreuzen Sie *Letzten ändern* an, um den letzten Commit zu ändern,
statt einen neuen anzulegen; eine leere Nachricht wird dann mit der des letzten Commits gefüllt. *Commit* ist
ausgegraut, bis etwas vorgemerkt ist und eine Nachricht dasteht. *Verwerfen...* nimmt nach einer Rückfrage die
Änderungen an der Datei unter dem Cursor zurück (oder an einer ganzen Gruppe, auf ihrer Überschrift); Dateien, die git
nicht verfolgt, bleiben unberührt.

Das Fenster liest das Arbeitsverzeichnis neu ein, sobald Navigator eine Datei speichert oder ein Kopieren, Verschieben
oder Löschen beendet.

Andere Plugins können dem *Git*-Menü des Fensters weitere Wege hinzufügen, die Nachricht zu schreiben: *Nachricht
vorschlagen (Assistent)...* des Assistant-Plugins schreibt eine aus dem Vorgemerkten.

## Zweige

Eine Box der Zweige: Der ausgecheckte ist ihr Titel, dann folgen *Neuer Zweig...*, *Tag oder Revision auschecken...*,
die lokalen Zweige und die entfernten. Die Wahl eines Zweigs öffnet, was sich mit ihm tun lässt:

- *Auschecken* wechselt zu ihm. Ein entfernter Zweig wird als neuer lokaler Zweig ausgecheckt, der ihm folgt.
- *Neuer Zweig davon...* legt einen Zweig an, der dort beginnt, und checkt ihn aus.
- *In aktuellen zusammenführen* führt ihn in den ausgecheckten Zweig zusammen. Hält die Zusammenführung bei Konflikten
  an, sagt das eine Box: Lösen Sie sie, merken Sie die Dateien im Commit-Fenster vor und committen Sie.
- *Umbenennen...* benennt einen lokalen Zweig um.
- *Löschen* löscht nach einer Rückfrage einen lokalen Zweig. Einer, dessen Commits auf keinem anderen Zweig liegen,
  wird erst nach einer zweiten Rückfrage gelöscht.

Wenn git ablehnt (etwa bei Änderungen im Arbeitsverzeichnis, die ein Auschecken überschreiben würde), wird seine
eigene Meldung gezeigt. Nach jeder Änderung lesen die Panels und die offenen Fenster des Plugins das Repository neu ein.

## Status in den Panels

In einem git-Arbeitsverzeichnis endet jede Datei und jedes Verzeichnis, das ein Panel auflistet, mit einem Buchstaben
in den Farben der *VCS*-Einträge von `Optionen > Farben`:

| Buchstabe | Bedeutung |
|---|---|
| `M` | Geändert |
| `A` | Hinzugefügt (vorgemerkt) |
| `D` | Gelöscht |
| `R` | Umbenannt oder kopiert |
| `?` | Nicht verfolgt |
| `!` | Ignoriert |
| `U` | Nicht zusammengeführt: ein zu lösender Konflikt |

Ein Verzeichnis nimmt den stärksten Buchstaben dessen an, was darunter geändert ist (`U`, dann `M`, `D`, `R`, `A`,
`?`); eine ignorierte Datei sagt nichts über ihr Verzeichnis. Der Titel des Panels nennt den Zweig und wie weit er
seinem Upstream voraus und hinterher ist (`main ↑2↓1`; ein abgelöster HEAD zeigt seinen Commit), und der Tooltip des
Titels sagt dasselbe in Worten. Der Zweig weicht, bevor der Pfad zu kurz zum Lesen abgeschnitten würde.

Git wird nach jedem Auflisten im eigenen Thread des Plugins gelesen, sodass ein langsames `git status` ein Panel nie
aufhält. Ist *Panels automatisch auffrischen* eingeschaltet (`Optionen > Dateimanager > Einstellungen`), wird ein
außerhalb von Navigator ausgeführtes `git add` oder `git commit` sofort sichtbar. Gelesen wird nur die lokale
Festplatte, nie ein Archiv oder eine *Suche:*-Liste.

## Einstellungen

`Optionen > Einstellungen > Git`:

| Einstellung | Was sie tut |
|---|---|
| *Commits pro Lesevorgang* | Wie viele Commits das Protokoll liest |
| *Commit-Graph zeichnen* | Der Graph neben den Betreffzeilen |
| *Log über alle Zweige öffnen* | Das Protokoll beginnt mit der Geschichte aller Zweige, sonst mit dem ausgecheckten Zweig |
| *Git-Status* | Der Buchstabe jeder Datei und der Zweig in den Panels ([Status in den Panels](#status-in-den-panels)) |
