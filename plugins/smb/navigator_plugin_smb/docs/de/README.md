# SMB (Windows-Freigabe)

Das Plugin SMB öffnet die Dateien einer Windows- oder Samba-Freigabe in einem Panel: Sie können sie durchsehen,
Dateien betrachten und bearbeiten und sie mit `F5` hinein- und herauskopieren. Es braucht das Python-Paket
`smbprotocol`, das mit dem Plugin installiert wird.

## Eine Freigabe öffnen

`Extras > Verbindung > SMB (Windows-Freigabe)...` (oder *SMB* unter *Verbindung* in der Liste von `Alt+F1`/`Alt+F2`)
öffnet einen Verbindungsmanager wie den der anderen Protokolle (die Seite *Verbindungen* der Hilfe). Der erste Name in
der Zeile *Freigabe/Verz.* ist die Freigabe, was darauf folgt, ein Verzeichnis darin: `public/docs`. Leer gelassen
listet das Panel die Freigaben des Servers auf.

Ein Passwort wird abgefragt, wenn der Server eines verlangt, und kann im Schlüsselbund des Desktops aufbewahrt werden.
Ohne *Benutzer* verbindet sich Navigator als Gast oder mit einem Kerberos-Ticket, das Sie bereits haben.

Von der Befehlszeile: `nav smb://user@server/share/dir`.

## Was funktioniert

Auflisten, Betrachten, Bearbeiten, Hinein- und Herauskopieren, Verzeichnisse anlegen, Umbenennen und Löschen
funktionieren wie auf der Festplatte. Windows-Berechtigungen werden weder angezeigt noch geändert.
