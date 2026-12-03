# Archive

Navigator zeigt ein Archiv als Verzeichnis: `Enter` auf einer zip- oder tar-Datei geht hinein, und die Dateien darin
lassen sich wie alle anderen ansehen und herauskopieren. Diese Seite behandelt das Öffnen, Erstellen und Entpacken
von Archiven.

## Ein Archiv öffnen

![Eine zip-Datei in einem Panel in der ausführlichen Ansicht: ihre Verzeichnisse und Dateien mit Größe, gepackter Größe, Verhältnis und Datum, sowie gepackte Größe und Verhältnis der Datei unter dem Cursor](shots/open-archive.svg)

`Enter` oder `Ctrl+PgDn` auf einem Archiv geht hinein; `..` an seiner obersten Ebene führt wieder heraus. `Enter`
erkennt ein Archiv an seinem Namen: `.zip`, `.tar.gz`, `.7z`, `.deb` und Ähnliches. *Datei > Archiv > Archiv
öffnen* oder `Ctrl+PgDn` öffnet die Datei unter dem Cursor unabhängig von ihrem Namen als Archiv; so sieht man in
eine statische Bibliothek (`.a`) hinein oder in ein AppImage, das `Enter` ausführen würde. Ist *ENTER öffnet Archiv*
auf der Seite [Dateipanels](settings.md#dateipanels) der Einstellungen nicht angekreuzt, tut das nur `Ctrl+PgDn`.

Darin kopiert `F5` Dateien heraus. Wo sich das Format ändern lässt, löscht `F8` Dateien, und Dateien lassen sich
auch hineinkopieren. Die ausführliche Ansicht zeigt für jede Datei die gepackte Größe und wie stark sie gepackt wurde.

| Format | Was es braucht | Änderbar |
|---|---|---|
| ZIP, TAR und mit gzip, bzip2 oder xz gepacktes TAR | Nichts | Ja |
| Eine einzelne mit gzip, bzip2, xz oder lzma gepackte Datei | Nichts | Nur diese eine Datei |
| TAR oder eine einzelne Datei, mit zstd gepackt | Das Programm `zstd`, vor Python 3.14 | Ja; bei einer einzelnen Datei nur diese Datei |
| 7Z | 7-Zip (`7z`, `7zz` oder `7za`) | Ja |
| RAR | `unrar` oder `7z` bzw. `7zz` von 7-Zip | Nur mit `rar` von RARLAB |
| Debian- und RPM-Pakete, CPIO, statische Bibliotheken (`.a`) | Nichts | Nein |
| SquashFS-Abbilder und AppImages | `unsquashfs` aus squashfs-tools | Nein |

Fehlt ein Programm, sagt `Enter`, welches zu installieren ist, statt die Datei auszuführen. Ein Archiv mit Passwort
fragt danach.

## Ein Archiv testen

*Datei > Archiv > Archiv testen* liest innerhalb eines Archivs die ausgewählten Dateien vollständig und prüft jede,
oder das ganze Archiv, wenn der Cursor auf `..` steht und nichts markiert ist. Eine Datei, die die Prüfung nicht
besteht, wird genannt. *Nur testen* im Dialog [Entpacken](#dateien-entpacken) tut dasselbe von außen.

## Ein Archiv erstellen

`Shift+F1` oder *Datei > Archiv > Archiv erstellen* packt die Auswahl in ein neues Archiv.

![Der Dialog Archiv erstellen: der Name des Archivs, sein Typ, die Kompression und drei Optionen](shots/create-archive.svg)

- *Archivdatei* ist der Name des Archivs. Die Zeile schlägt das Verzeichnis des anderen Panels vor; ein Name ohne
  Verzeichnis legt das Archiv im aktuellen an. *Baum* wählt das Verzeichnis aus einem Baum. Gibt es das Archiv
  bereits, werden Sie gefragt, ob Sie hinzufügen oder es ersetzen möchten.
- *Archivtyp* wählt das Format. Die Endung des Namens folgt dem Typ, und das Eintippen einer Endung wählt den Typ.
  Ein Typ, der ein nicht installiertes Programm braucht, ist ausgegraut, und die Zeile über den Schaltflächen sagt,
  welches.
- *Kompression* tauscht Zeit gegen Größe, von *Keine* bis *Ultra*. Stufen, die ein Format nicht hat, sind
  ausgegraut; ein einfaches TAR hat keine.
- *Passwort* verschlüsselt das Archiv. Es steht für ZIP und 7Z zur Verfügung, wenn 7-Zip installiert ist, und für
  RAR. Sie werden gebeten, es ein zweites Mal einzugeben.

Optionen:

- *Pfade speichern* behält im Archiv die Verzeichnisse jeder Datei, nicht nur ihren Namen.
- *Verschieben* löscht die Dateien, sobald sie im Archiv sind.
- *Symlinks folgen* packt das, worauf eine Verknüpfung zeigt, nicht die Verknüpfung selbst.

## Dateien entpacken

![Der Dialog Dateien entpacken: wohin entpackt wird, Mit Pfadnamen entpacken angekreuzt, Nur testen und die Schaltflächen OK, Abbrechen, Baum und Hilfe](shots/extract.svg)

`Shift+F2` auf einem Archiv oder *Datei > Archiv > Archiv entpacken* entpackt es in das Verzeichnis, das Sie
angeben. Innerhalb eines Archivs entpackt *Entpacken nach* die Auswahl.

- *Mit Pfadnamen entpacken* legt die Verzeichnisse des Archivs an. Ohne diese Option kommt jede Datei direkt in das
  Zielverzeichnis.
- *Nur testen* prüft das Archiv auf Fehler und schreibt nichts.

*Baum* wählt das Zielverzeichnis aus einem Baum.
