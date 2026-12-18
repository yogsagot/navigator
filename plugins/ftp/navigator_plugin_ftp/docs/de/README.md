# FTP

Das Plugin FTP öffnet die Dateien eines FTP- oder FTPS-Servers in einem Panel: Sie können sie durchsehen, Dateien
betrachten und bearbeiten und sie mit `F5` hinein- und herauskopieren. Es braucht nichts Installiertes: FTP ist Teil
von Python.

## Einen Server öffnen

`Extras > Verbindung > FTP...` (oder *FTP* unter *Verbindung* in der Liste von `Alt+F1`/`Alt+F2`) öffnet einen
Verbindungsmanager wie den der anderen Protokolle (die Seite *Verbindungen* der Hilfe), mit einer Zeile mehr:

- *Mit TLS verschlüsseln (FTPS)*: angekreuzt laufen Sitzung und Daten über TLS (`ftps://`); nicht angekreuzt
  einfaches FTP (`ftp://`). Eine neue Verbindung beginnt nicht angekreuzt.

Ein leer gelassener *Benutzer* meldet sich als anonymous (anonym) an. Ein Passwort wird abgefragt, wenn der Server
eines verlangt, und kann im Schlüsselbund des Desktops aufbewahrt werden.

Von der Befehlszeile: `nav ftp://user@host/dir` oder `nav ftps://host/`.

## Was funktioniert

Auflisten, Betrachten, Bearbeiten, Hinein- und Herauskopieren, Verzeichnisse anlegen, Umbenennen, Löschen und Ändern
der Rechte funktionieren wie auf der Festplatte. Ein Server, der seine Dateien mit `MLSD` auflistet, liefert ihre
genauen Zeiten; das `LIST` eines älteren Servers wird so gut gelesen, wie es geht. Eine Verbindung, die der Server
trennt, wird neu aufgebaut.
