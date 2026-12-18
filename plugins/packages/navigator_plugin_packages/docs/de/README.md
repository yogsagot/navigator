# Pakete

Das Plugin packages sagt Ihnen, aus welchem installierten Paket eine Datei stammt, und lässt Sie durchsehen, was jedes
Paket installiert hat. Es liest die eigene Paketdatenbank des Systems: die von dpkg unter Debian und Ubuntu, die von
pacman unter Arch, die von rpm unter Fedora und openSUSE.

## Die Spalte Paket

Das Fenster *Spalten einrichten* (`Alt+K`) bietet für die ausführliche Ansicht eine Spalte *Paket*, anfangs
ausgeschaltet: das Paket, das die jeweilige Datei installiert hat. Dateien, die kein Paket installiert hat, und
Verzeichnisse, die sich mehrere Pakete teilen, zeigen nichts. `Alt+B` (Sortierreihenfolge) bietet *nach Paket*.

Wenn die Spalte zum ersten Mal angezeigt wird, wird die Paketdatenbank im Hintergrund gelesen, was auf einem System mit
vielen Paketen einige Sekunden dauert; die Spalte füllt sich, sobald das erledigt ist. Neu gelesen wird sie erst, nachdem
Pakete installiert oder entfernt wurden.

## Paket dieser Datei

*Paket dieser Datei* im Kontextmenü einer Datei (unter *Plugins*) sagt, welches Paket sie installiert hat, mit dessen
Version, und bietet an, alle Dateien dieses Pakets als Suchliste aufzuführen, wie sie die Dateisuche liefert, um sie zu
betrachten oder zu kopieren; `..` führt zurück ins Verzeichnis.

Auf einem System, auf dem `/bin` ein Link auf `/usr/bin` ist, wird eine Datei gefunden, gleich unter welchem der beiden
Pfade ihr Paket sie aufgeführt hat.

## Installierte Pakete

`Extras > Verbindung > Installierte Pakete...` oder die Adresse `pkg:///` öffnet ein Panel mit jedem installierten
Paket und seiner installierten Größe. In einem Paket liegen die Dateien, die es installiert hat, in ihren Verzeichnissen,
so wie sie jetzt auf der Platte sind: `F3` betrachtet eine und `F5` kopiert sie heraus. Dort lässt sich nichts ändern.

In diesem Panel bringt *Zur Datei auf der Platte* im Kontextmenü (unter *Plugins*) das Panel zu der Datei, wo sie
wirklich liegt.
