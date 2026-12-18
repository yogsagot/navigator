# Klondike-Patience

Die Patience für einen Spieler. Wählen Sie `≡ > Spiele > Klondike-Patience`.

## Die Regeln

Das Kartenspiel wird in sieben Spalten ausgeteilt, die letzte Karte jeder Spalte offen; der Rest ist der Talon, oben
links. Bringen Sie alle 52 Karten auf die vier Zielstapel oben rechts: Jeder beginnt mit einem Ass und wird in einer
Farbe aufsteigend bis zum König aufgebaut.

- In den Spalten kommt eine Karte auf eine um einen Rang höhere der anderen Farbe (eine rote 7 auf eine schwarze 8).
  Eine so gebaute Reihe wird zusammen bewegt.
- Eine leere Spalte nimmt nur einen König (mit allem, was auf ihm aufgebaut ist).
- Werden die offenen Karten einer Spalte weggezogen, wird die Karte darunter aufgedeckt.
- Der Talon gibt auf die Ablage daneben, eine Karte auf einmal oder drei (siehe Einstellungen); nur die oberste Karte
  der Ablage kann gespielt werden. Ist der Talon leer, nimmt er die Ablage zurück und gibt erneut.

## Spielen

Mit der Maus: Klicken Sie auf eine Karte, um sie samt den Karten darauf aufzunehmen; klicken Sie auf einen Stapel, um
sie dort abzulegen. Ein Klick auf den Talon zieht. Ein Doppelklick schickt eine Karte auf ihren Zielstapel.

| Taste | Was sie tut |
|---|---|
| `Left`, `Right` | Den Cursor von Stapel zu Stapel bewegen |
| `1`–`7` | Zu dieser Spalte gehen |
| `Up`, `Down` | In einer Spalte die Karte, die aufgenommen wird (und mit ihr die unter ihr) |
| `Enter` | Aufnehmen oder auf dem Stapel des Cursors ablegen |
| `Esc` | Zurücklegen, was Sie aufgenommen haben (ist nichts aufgenommen: das Fenster schließen) |
| `Space` | Vom Talon ziehen |
| `F`, `Ins` | Die Karte unter dem Cursor auf ihren Zielstapel schicken |
| `Ctrl+Z`, `Alt+Backspace` | Rückgängig |
| `F3` | Rest ablegen: Sobald alle Karten offen liegen, geht alles Übrige von selbst hoch |
| `F2` | Neu geben |
| `F4` | Die Ergebnisse |
| `F5` | Die Einstellungen |

Was Sie aufgenommen haben, wird gelb angezeigt. Die verdeckten Karten einer Spalte sind zu einer Karte mit ihrer
Anzahl darauf zusammengefaltet. Die Züge und die Zeit stehen über dem Tisch; die Uhr beginnt mit Ihrem ersten Zug und
hält an, solange Sie in einem anderen Fenster sind.

## Ergebnisse

Für jede Art zu ziehen: die gespielten und die gewonnenen Spiele, der schnellste Sieg und der Sieg mit den wenigsten
Zügen. Ein Spiel zählt als gespielt, sobald Sie darin einen Zug gemacht haben.

## Einstellungen

Ziehen: eine Karte auf einmal oder drei Karten auf einmal (schwerer). OK gibt neu. Die Einstellung wird in
`navigator.ini` als `draw` unter `[plugin_klondike]` gespeichert.
