# Vergleichen

## Verzeichnisse vergleichen

*Panel > Verzeichnisse vergleichen* vergleicht die Dateien der beiden Panels nach Namen.

![Der Dialog Verzeichnisse vergleichen: was verglichen wird und was mit den abweichenden Dateien geschieht](shots/compare-directories.svg)

- *Größe vergleichen*, *Zeit vergleichen*, *Attribute vergleichen* und *Inhalt vergleichen* legen fest, wann zwei
  Dateien gleichen Namens als gleich gelten. Nur *Inhalt vergleichen* liest die Dateien und dauert länger.
- *Markieren* markiert in jedem Panel die Dateien, die im anderen keine Entsprechung haben. Werden die markierten
  Dateien hinüberkopiert, ist das andere Verzeichnis auf dem neuesten Stand.
- *Demarkieren* hebt stattdessen die Markierung dieser Dateien auf.
- *Fenster, rekursiv* vergleicht die Verzeichnisse mit ihrem gesamten Inhalt und öffnet das Fenster Synchronisieren.

## Synchronisieren

Das Fenster Synchronisieren listet jede Datei auf, die nur auf einer Seite liegt oder abweicht, das Verzeichnis des
linken Panels links. Jede Zeile hat eine Aktion: nach rechts kopieren, nach links kopieren, löschen oder
überspringen. Das Fenster schlägt eine vor, und das Menü *Synchronisieren* ändert sie für die Zeile unter dem Cursor
oder für alle Zeilen auf einmal.

![Das Fenster Synchronisieren: drei abweichende Dateien, jede mit der Richtung, in die sie kopiert würde, und den Größen und Daten auf beiden Seiten](shots/synchronize.svg)

- *Synchronisieren*, `F5`, führt die Aktionen nach einer Rückfrage aus.
- *Dateien vergleichen*, `Enter` oder `F3`, zeigt die beiden Dateien der Zeile nebeneinander.
- *Erneut vergleichen*, `Ctrl+R`, liest beide Verzeichnisse neu ein.
- *Nur links zeigen*, *Nur rechts zeigen*, *Verschiedene zeigen* und *Gleiche zeigen* wählen, welche Zeilen
  aufgeführt werden.
- *Baumansicht*, `Ctrl+T`, zeigt die Zeilen als Verzeichnisbaum.
- *Optionen* legt fest, wie Dateien verglichen werden, und eine [Dateimaske](panels.md#dateimasken) dafür, welche
  Dateien betrachtet werden.

### Optionen

*Optionen* im Fenster Synchronisieren legt fest, was und wie verglichen wird. *OK* vergleicht beide Verzeichnisse
erneut.

- *Dateimaske* wählt die Dateien, die betrachtet werden; leer wird alles verglichen. Muster werden durch `;`
  getrennt. Ein `-` vor einem Muster schließt dessen Dateien aus, und ein `/` danach bezeichnet Verzeichnisse:
  `*.py;-.git/`.
- *Zeiten sind gleich* sagt, wie nahe zwei Zeiten beieinander liegen müssen: *Exakt, auf die Sekunde*, *Innerhalb 2
  Sekunden (FAT)* oder *Innerhalb einer Minute (FTP)*.
- *Oder genau eine Stunde auseinander* lässt auch Zeiten im Abstand von einer Stunde als gleich gelten, was eine
  Sommerzeitumstellung bei einer FAT-Festplatte bewirkt.
- *Asymmetrisch: rechts wird Kopie von links* schlägt vor, zu löschen, was nur die rechte Seite hat, und jede
  abweichende Datei nach rechts zu kopieren, gleich welche neuer ist.

## Dateien vergleichen

*Datei > Dateien vergleichen* zeigt zwei Dateien nebeneinander, die Unterschiede markiert. Es nimmt die beiden
markierten Dateien des aktiven Panels. Ist keine markiert, nimmt es die Datei unter dem Cursor und die gleichnamige
Datei im anderen Panel oder, wenn es dort keine solche gibt, die Datei unter dem Cursor des anderen Panels.

![Zwei Fassungen einer Datei nebeneinander, die geänderten und hinzugefügten Zeilen markiert](shots/compare-files.svg)
