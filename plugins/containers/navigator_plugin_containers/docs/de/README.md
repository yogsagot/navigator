# Container und Android

Das Plugin Container und Android öffnet die Dateien in einem laufenden Docker- oder Podman-Container oder auf einem
Android-Telefon oder -Tablet in einem Panel: Sie können sie durchsehen, betrachten und bearbeiten und mit `F5` Dateien
hinein- und herauskopieren. Es öffnet dort auch eine Shell. Jeder Schritt führt einen Befehl aus: `docker exec`,
`podman exec` oder `adb shell`, daher muss der Befehl installiert sein. Ein Eintrag, dessen Befehl fehlt, ist
ausgegraut, und sein Tooltip sagt, was zu installieren ist.

## Einen Container oder ein Gerät öffnen

`Extras > Verbindung > Docker-Container...`, *Podman-Container...* oder *Android-Gerät (adb)...* (auch unter
*Verbindung* in der Liste von `Alt+F1`/`Alt+F2`) öffnet einen Verbindungsmanager wie den der anderen Protokolle. Unter
Ihren gespeicherten Verbindungen listet er auf, was gerade da ist: die laufenden Container mit ihren Images oder die
angeschlossenen Geräte mit ihren Modellen. Wählen Sie einen Eintrag und *Verbinden*. `Ctrl+R` liest die Liste neu, und
*Neu* behält den gewählten als gespeicherte Verbindung.

| Zeile | Was sie ist |
|---|---|
| *Container* | Der Name oder die ID des Containers |
| *Benutzer* | Als wer im Container ausgeführt wird (`exec -u`). Leer ist der eigene Benutzer des Containers |
| *Seriennummer* | Die Seriennummer des Geräts, wie `adb devices` sie auflistet. Ein Gerät im Netzwerk hat auch seinen Port |
| *Verzeichnis* | Wo das Panel beginnt. Leer ist das Arbeitsverzeichnis des Containers oder `/sdcard` auf einem Gerät |

Von der Befehlszeile: `nav docker://web/srv`, `nav podman://box/` oder `nav adb://R58M123ABC/sdcard/DCIM`.

Auf einem Gerät muss USB-Debugging eingeschaltet und für diesen Computer erlaubt sein. Ein Gerät, das es noch nicht
erlaubt hat, wird als *unauthorized* aufgeführt; erlauben Sie es auf dem Gerät und versuchen Sie es dann erneut.

## Was funktioniert

Betrachten, Bearbeiten, Hinein- und Herauskopieren, Verzeichnisse anlegen, Umbenennen, Löschen, Attribute und
Verknüpfungen funktionieren alle wie auf einem Server. Ein Container braucht eine Shell (`sh`) und die üblichen Werkzeuge
(`ls`, `stat`, `cat`), damit seine Dateien gelesen werden können; ein Container, der ohne sie gebaut wurde, lässt sich
nicht öffnen, was Navigator auch sagt. Hält ein Container an, während er angezeigt wird, wird die Verbindung
geschlossen, und das Panel kehrt zur Festplatte zurück.

## Eine Shell dort

`Extras > Remote-Shell > Docker-Container...`, *Podman-Container...* oder *Android-Gerät (adb)...* wählt im selben
Verbindungsmanager einen Ort und öffnet dort eine Shell in einem Fenster: `docker exec -it` mit der Login-Shell des
Benutzers oder `adb shell`, im gewählten Verzeichnis. Das Fenster schließt sich, wenn die Shell endet, und bleibt
offen, wenn der Befehl selbst fehlgeschlagen ist, damit Sie lesen können, warum.
