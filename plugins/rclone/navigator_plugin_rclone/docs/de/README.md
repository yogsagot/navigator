# rclone

Das Plugin rclone öffnet jedes Remote, das `rclone` kennt, in einem Panel -- Google Drive, OneDrive, Dropbox, Box,
pCloud, Mega, Backblaze B2, einen WebDAV-Server und rund siebzig weitere: Sie können sie durchsehen, Dateien betrachten
und bearbeiten und sie mit `F5` hinein- und herauskopieren. Es braucht den Befehl `rclone`; ohne ihn ist sein Eintrag
ausgegraut.

## Ein Remote öffnen

`Extras > Verbindung > rclone-Remote...` (oder *rclone-Remote* unter *Verbindung* in der Liste von `Alt+F1`/`Alt+F2`)
öffnet einen Verbindungsmanager wie den der anderen Protokolle (die Seite *Verbindungen* der Hilfe). Unter Ihren
gespeicherten Verbindungen listet er jedes Remote auf, das `rclone config` eingerichtet hat, mit seiner Art; wählen
Sie eines und *Verbinden*. `Ctrl+R` liest die Liste neu.

- *Remote* ist der Name des Remotes, genau so, wie `rclone config` es benannt hat.
- *Verzeichnis* ist, wo das Panel beginnt; leer ist die Wurzel des Remotes.
- *Konfigurieren...* führt `rclone config` in einem Fenster aus, um Remotes einzurichten, zu ändern oder zu entfernen.

Eine verschlüsselt gespeicherte rclone-Konfiguration fragt einmal nach ihrem Passwort, und es kann im Schlüsselbund
des Desktops aufbewahrt werden.

Von der Befehlszeile: `nav rclone://REMOTE/dir`.

## Was funktioniert

Auflisten, Betrachten, Bearbeiten, Hinein- und Herauskopieren, Verzeichnisse anlegen, Umbenennen und Löschen
funktionieren wie auf der Festplatte, soweit der Dienst es zulässt: Auf einem Remote, das kein Verzeichnis umbenennen
kann, wird das Verzeichnis kopiert und das Original gelöscht.
