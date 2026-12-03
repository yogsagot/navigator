# Orte außer der Festplatte

Ein Panel kann mehr zeigen als die Verzeichnisse Ihrer Festplatte. Wo es auch ist, Dateien werden auf dieselbe
Weise angesehen, bearbeitet, kopiert und gelöscht.

## Archive

`Enter` auf einem Archiv, etwa einer zip- oder tar-Datei, geht hinein, als wäre es ein Verzeichnis. Kopieren Sie
Dateien mit `F5` heraus oder hinein. [Archive](archives.md) beschreibt das Erstellen und Entpacken.

## Server, Container und Geräte

*Extras > Verbindung* öffnet ein Panel auf einem anderen Rechner oder Dienst. Jeder Eintrag führt eine Liste der
Verbindungen, die Sie hergestellt haben, um sich erneut zu verbinden; [Verbindungen](connections.md) beschreibt
seinen Dialog.

| Eintrag | Was er erreicht |
|---|---|
| *SSH (SFTP)*, `Alt+F11` | Einen Server über SSH |
| *FTP* | Einen FTP- oder FTPS-Server |
| *SMB* | Eine Windows-Freigabe |
| *S3* | Einen Bucket in S3 oder einem kompatiblen Dienst |
| *Docker-Container*, *Podman-Container* | Die Dateien in einem laufenden Container |
| *Android-Gerät (adb)* | Ein Telefon oder Tablet, über `adb` |
| *rclone-Remote* | Jedes in `rclone` eingerichtete Remote, etwa Google Drive oder Dropbox |
| *GVfs/KIO-Verbindung* | Alles, was der Desktop erreichen kann, etwa ein Telefon über MTP oder einen WebDAV-Server |

Ein Eintrag ist ausgegraut, wenn das Programm, das er braucht, nicht installiert ist; sein Tooltip nennt das
Programm.

Sie können auch dort, wo nach einem Verzeichnis gefragt wird, eine Adresse eintippen, etwa
`sftp://user@host/dir` oder `smb://host/share`.

*Extras > Remote-Shell* öffnet eine Shell auf dem Server, im Container oder auf dem Gerät. *Extras > Trennen*,
`Alt+H`, schließt eine Verbindung; ein Panel, das sie gezeigt hat, kehrt zur Festplatte zurück.

## Datenträger

*Laufwerk > Datenträger* listet die Festplatten und Wechselmedien auf und hängt sie ein, aus und wirft sie aus.

![Das Fenster Datenträger: drei Datenträger mit ihrem Typ, ihrem Füllstand, ihrem freien Platz und ihrer Größe](shots/volumes.svg)

### Festplattenabbilder

`Enter` auf einem Festplattenabbild, einer `.iso`- oder `.img`-Datei, oder *Laufwerk > Abbild einhängen* mit dem
Cursor darauf, hängt es schreibgeschützt ein und öffnet es im Panel. *Laufwerk > Abbild aushängen*, im Abbild oder
darauf, hängt es wieder aus und bringt die Panels, die darin waren, zur Abbilddatei zurück. Dafür ist udisks2 nötig,
das die meisten Desktops ausführen; *ENTER hängt Abbilder ein* auf der Seite
[Dateipanels](settings.md#dateipanels) der Einstellungen schaltet den Teil von `Enter` ab.

## Der Papierkorb

![Der Papierkorb in einem Panel: ein Verzeichnis und vier gelöschte Dateien, dazu, woher die Datei unter dem Cursor stammt und wann sie gelöscht wurde](shots/trash.svg)

`F8` verschiebt Dateien auf der Festplatte in den Papierkorb, statt sie zu löschen, wenn *F8 in den Papierkorb*
auf der Seite [Dateipanels](settings.md#dateipanels) der Einstellungen angekreuzt ist. Im Dialog
[Löschen](file-operations.md#löschen) ist dann *In den Papierkorb* angekreuzt; entfernen Sie das Häkchen, um die
Dateien endgültig zu löschen. [Rückgängig](file-operations.md#rückgängig), `Ctrl+Z`, nimmt das letzte Verschieben in den
Papierkorb zurück.

*Laufwerk > Papierkorb* oder ein Doppelklick auf den Papierkorb zeigt die Dateien im Papierkorb im aktiven Panel.
Die Zeile unter dem Panel sagt, woher die Datei unter dem Cursor stammt und wann sie gelöscht wurde.

- *Datei > Aus Papierkorb zurückholen* bringt die ausgewählten Dateien dorthin zurück, woher sie kamen.
- `F8` löscht sie dort endgültig.
- `F5` kopiert sie heraus, wie aus jedem Verzeichnis.

*Laufwerk > Papierkorb leeren* löscht nach einer Rückfrage alles im Papierkorb endgültig.

## Lesezeichen

`Alt+F1` und `Alt+F2` öffnen eine Liste der Verzeichnisse mit Lesezeichen für das linke und das rechte Panel,
`Alt+C` für das aktive. [Lesezeichen](bookmarks.md) enthält die Tasten der Liste.
