# Schlagwörter

Das Schlagwörter-Plugin versieht Dateien und Verzeichnisse mit Wörtern Ihrer Wahl („Arbeit“, „Rechnungen“, „zu lesen“)
und findet sie über ein Schlagwort wieder. Es sind dieselben Schlagwörter, die KDEs Dolphin verwendet: Sie werden bei
jeder Datei in ihrem erweiterten Attribut `user.xdg.tags` gespeichert, sodass ein in Navigator vergebenes Schlagwort
in Dolphin erscheint und umgekehrt, und sie wandern mit der Datei, wenn sie auf dieselbe Art von Datenträger kopiert
oder verschoben wird.

## Schlagwörter sehen

- Hinter einem Namen mit Schlagwörtern steht in den Panels ein `•`.
- Das Fenster *Spalten einrichten* (`Alt+K`) hat für die ausführliche Ansicht eine Spalte *Schlagwörter*, anfangs
  aus, die die Schlagwörter jeder Datei auflistet.
- `Alt+B` (Sortierreihenfolge) hat *nach Schlagwörtern*: Dateien mit Schlagwörtern zuerst, nach ihren Schlagwörtern
  gruppiert, die ohne zuletzt.

## Schlagwörter vergeben

Wählen Sie die Dateien aus (oder setzen Sie den Cursor auf eine) und wählen Sie
`Extras > Plugins > Schlagwörter > Schlagwörter vergeben...` oder *Schlagwörter...* im Kontextmenü des Panels (unter
*Plugins*). Das Fenster zeigt die Schlagwörter, die alle diese Dateien gemeinsam haben, durch Kommas getrennt. Ändern
Sie sie und drücken Sie `Enter`:

- ein hinzugefügtes Schlagwort wird jeder ausgewählten Datei gegeben;
- ein entferntes Schlagwort wird von jeder ausgewählten Datei genommen;
- die übrigen Schlagwörter jeder Datei bleiben unberührt.

Eine geleerte Zeile nimmt die gemeinsamen Schlagwörter weg. Ein Schlagwort kann kein Komma enthalten.

Schlagwörter werden so geschrieben wie Dateiattribute (`Alt+E`): Ein Plugin, das Ihre Dateien schützt, kann es also
ablehnen, und wo Ihnen die Berechtigung fehlt, wird *Als root* angeboten. `Datei > Rückgängig` (`Ctrl+Z`) stellt die
Schlagwörter wieder her, wie sie waren.

## Nach Schlagwort suchen

`Extras > Plugins > Schlagwörter > Nach Schlagwort suchen...` fragt nach einem Schlagwort und listet jede Datei und
jedes Verzeichnis unter dem Verzeichnis des Panels auf, das es trägt, in beliebiger Schreibweise (`Red` findet `red`).
Die Liste ist eine Suchliste: Arbeiten Sie mit den Dateien wie in jedem Panel, und `..` bringt Sie zurück.

## Wo Schlagwörter funktionieren

Nur bei Dateien auf der Festplatte dieses Computers, und nur dort, wo das Dateisystem erweiterte Attribute speichert.
Die üblichen Dateisysteme von Linux tun das (ext4, Btrfs, XFS und tmpfs bei neueren Kernels); FAT- und
exFAT-Laufwerke nicht, und manche Netzwerkfreigaben auch nicht. Eine Datei dort hat einfach keine Schlagwörter.
Archive und entfernte Panels haben ebenfalls keine.
