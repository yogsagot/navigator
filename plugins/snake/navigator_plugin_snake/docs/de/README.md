# Schlange

Steuern Sie eine Schlange über das Spielfeld zu ihrem Futter. Jeder Bissen macht sie um ein Glied länger und bringt
Punkte; stößt sie gegen die Mauer oder gegen sich selbst, ist das Spiel zu Ende. Wählen Sie `≡ > Spiele > Schlange`.

## Spielen

Das Spiel wartet auf die erste Pfeiltaste. Danach läuft die Schlange immer in die Richtung weiter, in die sie zuletzt
gelenkt wurde:

| Taste | Was sie tut |
|---|---|
| Pfeiltasten | Abbiegen. Zwei schnelle Richtungswechsel werden beide behalten, so gelingt auch eine enge Kehrtwende; direkt zurück zu lenken wird ignoriert |
| `Space`, `F3` | Pause oder weiter (auch ein Pfeil macht weiter) |
| `F2` | Ein neues Spiel |
| `F4` | Die Bestenliste |
| `F5` | Die Einstellungen |
| `Esc` | Das Fenster schließen |

Das Spiel hält von selbst an, sobald Sie in ein anderes Fenster wechseln. Die Punkte, die Länge der Schlange, das Tempo
und der bisher beste Punktestand stehen über dem Spielfeld. Füllen Sie das ganze Spielfeld, haben Sie gewonnen.

## Punkte

Ein Bissen zählt so viele Punkte wie das Tempo (1 bis 9), mit Mauern doppelt so viele: schnellere und schwerere Spiele
bringen mehr.

## Bestenliste

Die zehn besten Spiele werden aufbewahrt, mit und ohne Mauern getrennt. Ein Spiel, das gut genug für die Liste ist,
fragt nach Ihrem Namen.

## Einstellungen

| Auswahl | Was sie tut |
|---|---|
| Tempo | 1 (am langsamsten) bis 9 |
| Mauern | An: Der Rand des Spielfelds beendet das Spiel. Aus: die Schlange kommt auf der anderen Seite heraus (und zählt halb) |

OK beginnt ein neues Spiel. Beides wird in `navigator.ini` unter `[plugin_snake]` gespeichert (`speed`, `walls`).
