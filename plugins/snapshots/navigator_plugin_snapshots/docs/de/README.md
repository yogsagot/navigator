# Snapshots

Das Snapshots-Plugin zeigt frühere Versionen eines Verzeichnisses oder einer Datei, aus den Snapshots, die Ihr
Dateisystem ohnehin anlegt:

| Art | Woher sie kommen |
|---|---|
| snapper | Btrfs-Snapshots, die snapper anlegt (openSUSE, Fedora und andere), mit Datum und Beschreibung |
| Timeshift | Die Snapshots von Timeshift, im Btrfs-Modus und im rsync-Modus (auch auf einem anderen Laufwerk) |
| ZFS | Die Snapshots eines ZFS-Datasets |
| `.snapshot` | Die Snapshots, die ein NetApp- oder anderer Dateiserver über NFS oder SMB anbietet |

Nichts wird verändert: Die Snapshots werden nur gelesen, und etwas zurückzuholen ist ein gewöhnliches Kopieren.

## Frühere Versionen

`Laufwerk > Plugins > Frühere Versionen...` listet die Snapshots auf, die das Verzeichnis des aktiven Panels enthalten,
die neuesten zuerst, mit Datum, Art, Name und Beschreibung. Bei einem Snapshot, der aufgenommen wurde, bevor es das
Verzeichnis gab, steht *(damals nicht vorhanden)*. Wählen Sie einen aus: Das aktive Panel wechselt in das Verzeichnis,
wie es in diesem Snapshot war, und das andere Panel in das Verzeichnis, wie es jetzt ist. Um eine Datei
wiederherzustellen, kopieren Sie sie mit `F5` hinüber.

Steht das Panel bereits in einem Snapshot, beginnt die Liste mit *Aktuelle Version*, die es zum Verzeichnis
zurückbringt, wie es jetzt ist.

## Mit Snapshot vergleichen

`Laufwerk > Plugins > Mit Snapshot vergleichen...` fragt auf dieselbe Weise nach einem Snapshot, stellt die Panels
nebeneinander und öffnet das Fenster *Synchronisieren*: jede Datei, die sich zwischen dem Snapshot und jetzt
unterscheidet, durch beide Bäume hinab. Dessen `F5` kopiert die gewählte Seite hinüber, wie bei
`Verzeichnisse vergleichen`.

## Versionen einer Datei

*Versionen dieser Datei* im Kontextmenü einer Datei (unter *Plugins*) listet die Kopie dieser Datei in jedem Snapshot
auf, der eine hat, die neueste zuerst. An Größe und Datum sieht man, welche sich unterscheiden. `F3` zeigt eine an,
`F5` kopiert sie zurück, und `..` kehrt ins Verzeichnis zurück.

## Wenn nichts gefunden wird

- Das Verzeichnis liegt auf einem Dateisystem ohne Snapshots (ext4, XFS ohne LVM-Snapshots): Es gibt nichts zu zeigen.
- Die Snapshots gehören root. Unter openSUSE kann nur root `/.snapshots` lesen, und das Plugin sagt das, statt nichts
  zu finden. Starten Sie Navigator als root oder erlauben Sie Ihrem Benutzer, die Snapshots zu lesen, um sie zu sehen.
- ZFS-Snapshots werden nach Namen aufgelistet, ohne hineinzuschauen; ein Snapshot, der aufgenommen wurde, bevor es das
  Verzeichnis gab, fällt daher erst auf, wenn Sie ihn öffnen.
