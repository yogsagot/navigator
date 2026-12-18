# Reversi

Ein Brettspiel für zwei Seiten, Dunkel und Hell. Spielen Sie gegen den Computer oder gegen einen anderen Menschen an
derselben Tastatur. Wählen Sie `≡ > Spiele > Reversi`.

## Die Regeln

Jeder Zug setzt einen Stein Ihrer Farbe so auf ein leeres Feld, dass er eine gerade Reihe (waagerecht, senkrecht oder
diagonal) von Steinen der anderen Seite zwischen sich und einem anderen Ihrer Steine einschließt. Jeder
eingeschlossene Stein wird auf Ihre Farbe umgedreht. Dunkel zieht zuerst. Eine Seite ohne möglichen Zug passt; kann
keine Seite mehr ziehen, ist das Spiel zu Ende, und die Seite mit mehr Steinen gewinnt.

## Spielen

Die Felder, auf die Sie ziehen können, sind mit einem kleinen Punkt markiert.

| Taste | Was sie tut |
|---|---|
| Pfeiltasten | Den Cursor bewegen |
| `Enter`, `Space` | Auf das Feld unter dem Cursor setzen |
| `Ctrl+Z`, `Alt+Backspace` | Rückgängig: gegen den Computer bis zu Ihrem letzten Zug |
| `F2` | Ein neues Spiel |
| `F4` | Ihre Bilanz gegen den Computer |
| `F5` | Die Einstellungen |
| `Esc` | Das Fenster schließen |

Ein Klick auf ein Feld setzt dorthin. Die Steine jeder Seite werden über dem Brett gezählt. Darunter sagt das Fenster,
wer am Zug ist, welches Feld der Computer gespielt hat, wann eine Seite passt und wer gewonnen hat. Der letzte Zug des
Computers wird auf einer anderen Farbe gezeigt.

## Ergebnisse

Die Spiele, die Sie gegen den Computer gewonnen, verloren und unentschieden gespielt haben, werden für jede
Spielstärke aufbewahrt.

## Einstellungen

| Auswahl | Was sie tut |
|---|---|
| Gegner | Der Computer oder ein anderer Mensch (Sie wechseln sich an der Tastatur ab) |
| Spielstärke | Leicht (schaut einen Zug voraus und liegt nicht immer richtig), Normal (drei Züge voraus), Stark (denkt bis zu einer Sekunde pro Zug nach, so weit voraus, wie es reicht) |
| Ihre Farbe | Dunkel, das zuerst zieht, oder Hell |

OK beginnt ein neues Spiel. Die Einstellungen werden in `navigator.ini` unter `[plugin_reversi]` gespeichert.
