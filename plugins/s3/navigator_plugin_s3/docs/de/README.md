# Amazon S3

Das Plugin S3 öffnet Buckets in einem Panel: bei Amazon S3 oder bei jedem Dienst, der dessen Protokoll spricht, etwa
MinIO, Ceph, Cloudflare R2, Backblaze B2, Wasabi oder DigitalOcean Spaces. Sie können sie durchsehen, Dateien
betrachten und bearbeiten und Dateien mit `F5` hinein- und herauskopieren. Es braucht das Python-Paket `boto3`, das
bei der Installation des Plugins mitkommt.

## Einen Bucket öffnen

`Extras > Verbindung > S3 (Amazon S3)...` (oder *S3* unter *Verbindung* in der Liste von `Alt+F1`/`Alt+F2`) öffnet
einen Verbindungsmanager wie den der anderen Protokolle (die Seite *Verbindungen* der Hilfe), mit diesen Zeilen:

| Zeile | Was sie ist |
|---|---|
| *Endpunkt* | Die Adresse des Dienstes. Eine neue Verbindung beginnt mit der von Amazon, `s3.amazonaws.com`; eine regionale wie `s3.eu-west-1.amazonaws.com` funktioniert ebenso. Jede andere Adresse, etwa `minio.lan:9000`, ist ein eigener Dienst |
| *Zugriffsschlüssel* | Wer Sie sind. Leer verwendet die bereits eingerichteten AWS-Zugangsdaten (die Umgebung, `~/.aws`, die Rolle einer Instanz); der Name eines Profils aus `~/.aws` verwendet dieses Profil; alles andere ist eine Zugriffsschlüssel-ID (access key ID), und ihr geheimer Schlüssel wird wie ein Passwort abgefragt |
| *Bucket/Verz.* | Der Bucket und ein Verzeichnis darin, wo das Panel beginnt. Leer listet die Buckets auf |
| *Mit TLS verschlüsseln (HTTPS)* | Angekreuzt wird der Dienst über HTTPS erreicht (`s3://`); nicht angekreuzt über einfaches HTTP (`s3+http://`), wie es ein MinIO auf dem Nachbarrechner oft ist |

Der geheime Schlüssel kann, wenn er abgefragt wird, im Schlüsselbund des Desktops aufbewahrt werden; anderswo wird er
nie gespeichert.

Von der Befehlszeile: `nav s3://s3.amazonaws.com/bucket/dir` oder `nav s3+http://KEY@minio.lan:9000/bucket`.

## Was angezeigt wird

Die Wurzel listet die Buckets des Kontos auf. Ein Schlüssel, der sie nicht auflisten darf, kann trotzdem einen Bucket
über seinen Namen öffnen. Innerhalb eines Buckets sind die Verzeichnisse die Präfixe der Objekte bis zu einem `/`.

- Eine Datei wird beim Hineinkopieren als Ganzes hochgeladen: eine große geht in Teilen hoch, während sie gelesen wird.
- Das Umbenennen einer Datei kopiert sie auf dem Server und löscht das Original. Ein Verzeichnis wird kopiert und dann
  gelöscht.
- Objekte haben keine Rechte, Eigentümer oder Links, die sich setzen ließen, und ihre Zeit ist die ihres Hochladens.

## Wenn es scheitert

Ein Endpunkt, der nicht erreichbar ist, schließt die Verbindung, und das Panel kehrt zur Festplatte zurück. Ein
falscher geheimer Schlüssel wird erneut abgefragt. Ganz ohne Zugangsdaten fordert Navigator auf, einen
Zugriffsschlüssel anzugeben oder einen in `~/.aws` einzurichten.
