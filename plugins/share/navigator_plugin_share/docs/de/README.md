# Web-Freigabe

Das Plugin Web-Freigabe schickt Dateien an ein Telefon, ein Tablet oder einen anderen Computer im selben Netzwerk, ohne
Kabel, Cloud oder Apps: Navigator bietet die Dateien auf einer vorübergehenden Webseite an, und das andere Gerät öffnet
sie, indem es einen QR-Code scannt.

## Freigeben

Wählen Sie Dateien (und Verzeichnisse) aus und wählen Sie `Extras > Plugins > Web-Freigabe...` oder
*Im Netzwerk freigeben...* im Kontextmenü (unter *Plugins*). Es öffnet sich ein Fenster mit:

- einem QR-Code: Scannen Sie ihn mit der Kamera des Telefons, um die Seite zu öffnen;
- der Adresse, zum Eintippen in den Browser eines anderen Computers (*Adresse kopieren* legt sie in die
  Zwischenablage);
- der Anzahl der bisherigen Downloads, im Titel und neben der Adresse.

Die Seite listet auf, was freigegeben ist: jede Datei zum Herunterladen, jedes Verzeichnis als zip seines Inhalts und,
bei mehr als einem Eintrag, alles zusammen als ein zip. Schließen Sie das Fenster oder drücken Sie *Freigabe beenden*,
um die Freigabe zu beenden; sie endet auch, wenn Navigator beendet wird. Während der Freigabe können Sie in Navigator
weiterarbeiten.

## Was Sie zur Sicherheit wissen sollten

- Die Adresse enthält einen zufälligen Code. Ein Gerät ohne ihn – oder mit einem falschen – bekommt *not found*, und
  nichts anderes wird je angeboten: nur das, was Sie ausgewählt haben, nie andere Dateien des Computers. Ein Link in
  einem freigegebenen Verzeichnis, der aus ihm hinausführt, bleibt aus dessen zip heraus.
- Die Freigabe gilt nur im lokalen Netzwerk und nur so lange, wie ihr Fenster offen ist.
- Die Seite ist schlichtes HTTP, nicht HTTPS: Jeder im selben Netzwerk, der die Adresse sieht, könnte die Dateien
  abrufen. Nutzen Sie sie in einem Netzwerk, dem Sie vertrauen (zu Hause, nicht im Wi-Fi eines Cafés).
- Eine Firewall auf diesem Computer kann andere Geräte aussperren: Erlauben Sie den Port, der in der Adresse steht,
  oder legen Sie einen festen Port fest (siehe unten) und erlauben Sie diesen.

## Dateien empfangen

Ist `allow_upload` eingeschaltet, hat die Seite außerdem *Send files here* (Dateien hierher senden): Vom Telefon
gesendete Dateien landen im Verzeichnis des Panels, unter ihren eigenen Namen (nummeriert, wenn der Name vergeben ist),
jede nicht größer als das Limit. Anfangs aus.

## Einstellungen

In `navigator.ini`, unter `[plugin_share]`:

| Einstellung | Was sie tut |
|---|---|
| `allow_upload` | Die Seite nimmt an sie gesendete Dateien an (anfangs aus) |
| `max_upload_mib` | Die größte Datei, die gesendet werden kann, in MiB (2048) |
| `address` | Die Adresse, auf der freigegeben wird; leer: die Adresse dieses Computers im lokalen Netzwerk |
| `port` | Der Port; 0 (anfangs): irgendein freier |

Der QR-Code braucht das Python-Paket `segno`; ohne es zeigt das Fenster nur die Adresse.
