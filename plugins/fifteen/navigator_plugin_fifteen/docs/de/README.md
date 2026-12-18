# Fünfzehnerspiel

Das Schiebepuzzle: nummerierte Steine in einem Quadrat mit einer Lücke, die wieder in die richtige Reihenfolge
geschoben werden, die 1 oben links und die Lücke unten rechts. Wählen Sie `≡ > Spiele > Fünfzehnerspiel`.

## Spielen

- Eine Pfeiltaste schiebt den Stein neben der Lücke in sie hinein: `Left` schiebt den Stein rechts von der Lücke nach
  links.
- Ein Klick auf einen beliebigen Stein in der Zeile oder Spalte der Lücke schiebt ihn und die Steine zwischen ihm und
  der Lücke um je einen Platz.
- Ein Stein, der schon an seinem Platz liegt, wird in einer anderen Farbe gezeichnet.

Die Züge und die Zeit stehen über dem Spielfeld. Die Uhr beginnt mit dem ersten Zug und hält an, solange Sie in einem
anderen Fenster sind. Jede Mischung ist lösbar.

| Taste | Was sie tut |
|---|---|
| `F2` | Ein neues Spiel |
| `F4` | Die Bestenliste |
| `F5` | Die Einstellungen |
| `Esc` | Das Fenster schließen |

Dasselbe steht im Menü *Spiel* des Fensters und in seinem Kontextmenü (Rechtsklick).

## Bestenliste

Für jede Spielfeldgröße werden die zehn besten Spiele aufbewahrt: die mit den wenigsten Zügen zuerst, die Zeit
daneben. Ein Spiel, das gut genug für die Liste ist, fragt nach Ihrem Namen.

## Einstellungen

Die Größe des Spielfelds: 3 × 3 (acht Steine), 4 × 4 (das klassische Fünfzehnerspiel), 5 × 5 oder 6 × 6. OK beginnt
darauf ein neues Spiel. Sie wird in `navigator.ini` als `size` unter `[plugin_fifteen]` gespeichert.
