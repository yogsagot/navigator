# Verbindungen

Wie ein Panel auf einen Server gebracht wird und wie die Verbindungen, die Sie verwenden, gespeichert werden. Was die
einzelnen Arten von Orten sind und auf welchen anderen Wegen man sie erreicht, steht unter [Orte außerhalb der
Festplatte](drives.md).

## Der Verbindungsmanager

Jeder Eintrag von *Extras > Verbindung*, etwa *SSH (SFTP)* (`Alt+F11`), öffnet links die für dieses Protokoll
gespeicherten Verbindungen und rechts die Zeilen einer Verbindung.

![Der SSH-Verbindungsdialog: links drei gespeicherte Verbindungen, rechts Name, Host, Benutzer, Port und Verzeichnis der ersten](shots/link-manager.svg)

- Der Dialog öffnet sich mit leeren Zeilen. Füllen Sie sie aus und drücken Sie *Verbinden* für eine Verbindung, die
  nicht gespeichert wird.
- Wählen Sie unter *Gespeichert* eine Verbindung, um sie in die Zeilen zu übernehmen. Ein Doppelklick verbindet mit
  ihr.
- *Neu* legt eine gespeicherte Verbindung an, unter einem Namen, den Sie überschreiben können. *Speichern* speichert,
  was Sie geändert haben; eine geänderte Verbindung ist mit `*` gekennzeichnet, und beim Verlassen wird gefragt, ob
  gespeichert werden soll. *Löschen* entfernt die Verbindung.
- *Verbinden* schickt das aktive Panel dorthin. Aus *Extras > Remote-Shell* öffnet es stattdessen eine Shell in einem
  Fenster.

Die Zeilen sind die einer [Verbindung](#eine-verbindung). Jede merkt sich, was sie zuvor enthielt; `Down` in einer Zeile
öffnet ihren Verlauf.

Der SSH-Manager hat drei weitere:

- *ssh-Optionen* werden an `ssh` übergeben, wenn eine Remote-Shell geöffnet wird.
- *Weiterleitungen* legt die [Port-Weiterleitungen](#port-weiterleitungen) der Verbindung fest.
- *Schlüssel kopieren* legt einen Ihrer öffentlichen Schlüssel auf dem Server ab, sodass spätere Verbindungen kein
  Passwort brauchen.

*Konfigurieren* im rclone-Manager führt `rclone config` aus, um Remotes einzurichten.

## Eine Verbindung

![Der ausgefüllte SSH-Verbindungsdialog: Host, Benutzer, Port, Verzeichnis und Name, und In Linkliste speichern](shots/connect.svg)

| Zeile | Was sie ist |
|---|---|
| *Host* | Name oder Adresse des Servers. Bei SSH funktioniert ein `Host`-Name aus `~/.ssh/config`, und was die Datei angibt, ergänzt einen leer gelassenen Benutzer und Port |
| *Benutzer* | Der Benutzer, als der verbunden wird |
| *Port* | Der Port, wenn es nicht der übliche des Protokolls ist |
| *Verzeichnis* | Wo das Panel auf dem Server beginnt |
| *Name* | Der Name, unter dem die Verbindung gespeichert wird |

Die Zeilen unterscheiden sich je nach Protokoll ein wenig: Eine FTP-Verbindung hat *Mit TLS verschlüsseln*, was sie
zu FTPS macht, und ein GVfs/KIO-Ort hat nur einen *Name* und eine *URI*.

*In Linkliste speichern* speichert die Verbindung unter ihrem Namen, um sich in einem Schritt erneut zu verbinden.

## Passwörter und Passphrasen

Das Passwort eines Servers oder die Passphrase eines privaten Schlüssels wird abgefragt, wenn die Verbindung eines
braucht. *Im Schlüsselbund speichern* merkt es sich im Schlüsselbund des Desktops, sodass es nicht erneut abgefragt
wird. Es wird nur angezeigt, wo es einen Schlüsselbund gibt, der es aufbewahren kann.

## Ein unbekannter Host-Schlüssel

Wenn Sie sich zum ersten Mal mit einem SSH-Server verbinden, steht sein Host-Schlüssel nicht in
`~/.ssh/known_hosts`, und Sie werden gefragt, ob Sie fortfahren möchten, so wie `ssh` fragt.

![Die Frage Unbekannter SSH-Host: der Host, sein Schlüsseltyp und Fingerabdruck, und die Schaltflächen Akzeptieren, Speichern und Abbrechen](shots/host-key.svg)

- *Akzeptieren* vertraut dem Schlüssel nur für diese Verbindung.
- *Speichern* schreibt ihn zusätzlich in `~/.ssh/known_hosts`, sodass Sie nicht erneut gefragt werden.
- *Abbrechen* verbindet nicht.

Vergleichen Sie den angezeigten Fingerabdruck vor dem Akzeptieren mit einem, den Sie vom Administrator des Servers
erhalten haben.

## Port-Weiterleitungen

*Weiterleitungen* im SSH-Manager listet die Port-Weiterleitungen einer Verbindung auf. *Hinzu*, *Bearb* und
*Löschen* ändern die Liste, die beim Speichern mit der Verbindung gespeichert wird.

![Der Dialog Port-Weiterleitungen: zwei lokale Weiterleitungen, eine entfernte und eine dynamische SOCKS-Weiterleitung, mit Hinzu, Bearb und Löschen](shots/port-forwards.svg)

| Art | Wirkung |
|---|---|
| *Lokal (-L)* | Ein Port auf diesem Rechner führt zum Ziel, das vom Server aus erreicht wird |
| *Entfernt (-R)* | Ein Port auf dem Server führt zum Ziel, das von diesem Rechner aus erreicht wird |
| *Dynamisch, SOCKS (-D)* | Ein Port auf diesem Rechner ist ein SOCKS-Proxy über den Server |

*Lausch-Adresse* und *Lausch-Port* sind das Ende, das auf Verbindungen wartet, *Zielhost* und *Ziel-Port* der Ort,
an den sie weitergeleitet werden. Eine dynamische Weiterleitung hat kein Ziel.

## Gespeicherte Verbindungen

*Extras > Gespeicherte Verbindungen* listet die gespeicherten Verbindungen aller Protokolle in einem Dialog auf.
*Verbinden* öffnet die unter dem Cursor, *Bearb* ändert sie, *Hinzu* legt eine neue an und *Löschen* entfernt sie.
Die Änderungen werden gespeichert, wenn Sie den Dialog mit *OK* verlassen.

![Der Dialog Gespeicherte Verbindungen: fünf Verbindungen über SFTP, FTP, SMB und S3, jede mit Name, Protokoll und Server](shots/saved-links.svg)

*Extras > Trennen*, `Alt+H`, schließt eine Verbindung; ein Panel, das sie anzeigte, kehrt auf die Festplatte zurück.
