# Sicherungen

Das Backups-Plugin öffnet Repositorys von [restic](https://restic.net) und [BorgBackup](https://www.borgbackup.org) in
einem Panel. Die Snapshots eines Repositorys erscheinen als Verzeichnisse, und in jedem liegt, was er gesichert hat.
`F3` zeigt eine Datei so, wie sie damals war, und `F5` kopiert Dateien und Verzeichnisse hinaus ins andere Panel: Sie
können genau das wiederherstellen, was Sie brauchen, ohne den ganzen Snapshot wiederherzustellen. Von hier aus lässt
sich in einem Repository nichts ändern.

Das Plugin ruft `restic` oder `borg` selbst auf, das von Ihnen benutzte muss also installiert sein. Fehlt ein Befehl,
ist sein Menüeintrag ausgegraut und sagt, was zu installieren ist.

## Ein Repository öffnen

- `Extras > Verbindung > restic-Repository...` oder `borg-Repository...`, oder dieselben Einträge unter *Verbindung*
  in der Liste von `Alt+F1`/`Alt+F2`. Geben Sie das Repository so an, wie Sie es dem Werkzeug geben würden: ein
  Verzeichnis wie `/srv/backup` oder ein entferntes wie `sftp:ann@nas:/srv/restic`, `s3:s3.amazonaws.com/bucket`
  oder `ssh://ann@nas/./borg`.
- Auf dem Verzeichnis eines Repositorys in einem Panel *Plugins > Als Backup-Repository öffnen* im Kontextmenü.

`Alt+H` (Trennen) schließt es, wie jede Verbindung.

## Was angezeigt wird

| Wo | Was |
|---|---|
| Die Wurzel | restic: jeder Snapshot, benannt nach dem Zeitpunkt seiner Aufnahme und seiner kurzen ID (`2026-12-08_101500_ab12cd34`). borg: jedes Archiv unter seinem eigenen Namen |
| In einem Snapshot | Die Dateien und Verzeichnisse, die er gesichert hat, mit Größen, Zeiten und Rechten; Verknüpfungen zeigen, wohin sie verwiesen |

restic listet ein Verzeichnis nach dem anderen, sodass selbst ein riesiger Snapshot schnell aufgeht. borg kann ein
Archiv nur als Ganzes auflisten, deshalb liest der erste Schritt in ein borg-Archiv alle seine Dateinamen (einmal: die
Liste wird behalten). Ein großes Archiv kann eine Weile dauern.

`F3` holt zuerst die ganze Datei, weil keines der beiden Werkzeuge einen Teil einer Datei lesen kann.

## Passwörter

Ist das Repository verschlüsselt, fragt Navigator nach seinem Passwort (borg nennt es Passphrase), und *Im
Schlüsselbund speichern* bewahrt es im Schlüsselbund des Desktops auf. Es erreicht das Werkzeug über dessen Umgebung
(`RESTIC_PASSWORD`, `BORG_PASSPHRASE`), nie über eine Befehlszeile, die andere Programme sehen könnten.

Gibt Ihre Umgebung dem Werkzeug sein Passwort bereits (`RESTIC_PASSWORD_FILE`, `RESTIC_PASSWORD_COMMAND`,
`BORG_PASSCOMMAND` und dergleichen), wird nichts gefragt.

Das Plugin liest restic-Repositorys, ohne sie zu sperren (`--no-lock`), und kann sie daher durchsehen, während eine
Sicherung läuft. Für borg wird die Befehlszeile von 1.x verwendet.
