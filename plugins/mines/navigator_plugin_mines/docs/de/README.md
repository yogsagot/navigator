# Minen

Das Minensuchspiel: Unter einigen Feldern des Spielfelds liegen Minen. Decken Sie jedes Feld auf, das keine Mine ist;
ein aufgedecktes Feld zeigt, wie viele Minen es berühren. Wer eine Mine aufdeckt, hat verloren. Wählen Sie
`≡ > Spiele > Minensuche`.

## Spielen

Das erste Feld ist nie eine Mine und deckt einen Bereich auf, von dem aus Sie beginnen. Ein Feld ohne Minen ringsum
deckt auch seine Nachbarn auf. Markieren Sie ein Feld, bei dem Sie sicher sind, mit einer Flagge; der Zähler über dem
Spielfeld zeigt die übrigen Minen abzüglich Ihrer Flaggen.

| Maus | Was sie tut |
|---|---|
| Linke Taste | Deckt das Feld auf. Auf einer aufgedeckten Zahl, deren Flaggen alle gesetzt sind, deckt sie alle anderen Felder ringsum auf |
| Rechte Taste | Setzt eine Flagge auf ein Feld; noch einmal ein Fragezeichen (siehe Einstellungen); noch einmal nichts |
| Mittlere Taste | Deckt rings um eine aufgedeckte Zahl auf, wie es die linke Taste auf ihr tut |

| Taste | Was sie tut |
|---|---|
| Pfeiltasten, `Home`, `End`, `PgUp`, `PgDn` | Den Cursor bewegen |
| `Space`, `Enter` | Das Feld aufdecken oder rings um eine aufgedeckte Zahl |
| `F`, `Ins` | Flagge, Fragezeichen, nichts |
| `F2` | Ein neues Spiel |
| `F4` | Die Bestzeiten |
| `F5` | Die Einstellungen |
| `Esc` | Das Fenster schließen |

Die Uhr beginnt mit dem ersten Feld und hält an, solange Sie in einem anderen Fenster sind.

## Bestzeiten

Für jedes Spielfeld werden die zehn besten Zeiten aufbewahrt. Eine Zeit, die gut genug für die Liste ist, fragt nach
Ihrem Namen.

## Einstellungen

| Auswahl | Was sie tut |
|---|---|
| Feld | Anfänger (9 × 9, 10 Minen), Fortgeschritten (16 × 16, 40 Minen), Experte (30 × 16, 99 Minen) oder Benutzerdefiniert |
| Breite, Höhe, Minen | Das benutzerdefinierte Spielfeld: 5 bis 30 breit, 5 bis 16 hoch, mindestens eine Mine und ein freies Feld |
| Fragezeichen | Der zweite Rechtsklick auf eine Flagge macht ein Fragezeichen daraus; ausgeschaltet entfernt er die Flagge |

OK beginnt ein neues Spiel. Die Einstellungen werden in `navigator.ini` unter `[plugin_mines]` gespeichert.
