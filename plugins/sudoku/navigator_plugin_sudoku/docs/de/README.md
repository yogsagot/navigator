# Sudoku

Füllen Sie das Raster so, dass jede Zeile, jede Spalte und jeder 3 × 3-Block die Ziffern 1 bis 9 je einmal enthält.
Wählen Sie `≡ > Spiele > Sudoku`. Jedes Rätsel wird neu erzeugt und hat genau eine Lösung.

## Spielen

| Taste | Was sie tut |
|---|---|
| Pfeiltasten | Den Cursor bewegen (über einen Rand hinaus geht es auf der anderen Seite weiter) |
| `1`–`9` | Die Ziffer eintragen; dieselbe Ziffer noch einmal löscht sie |
| `Del`, `Backspace`, `0` | Das Feld leeren |
| `Ins`, `P` | Bleistiftmodus ein oder aus: Ziffern werden dann zu Notizen |
| `Alt+1`–`Alt+9` | Eine Notiz, in beiden Modi |
| `F3` | Ein Tipp |
| `F6` | Prüfen |
| `Ctrl+Z`, `Alt+Backspace` / `Ctrl+Y` | Rückgängig / Wiederholen |
| `F2` | Ein neues Rätsel |
| `F4` | Die Bestzeiten |
| `F5` | Die Einstellungen |
| `Esc` | Das Fenster schließen |

Ein Klick wählt ein Feld. Die vorgegebenen Ziffern des Rätsels sind fett und lassen sich nicht ändern. Eine Ziffer,
die mit einer anderen in ihrer Zeile, ihrer Spalte oder ihrem Block kollidiert, wird rot angezeigt, und jedes Feld mit
der Ziffer unter dem Cursor wird markiert.

**Notizen**: kleine Ziffern in einem Feld (bis zu drei werden gezeigt; die Zeile unter dem Raster listet alle des
Felds unter dem Cursor auf). Eine eingetragene Ziffer wird aus den Notizen ringsum entfernt.

**Tipp** füllt ein Feld und sagt, warum: die einzige Ziffer, die hineinpasst, oder der einzige verbleibende Platz für
eine Ziffer in ihrer Zeile, ihrer Spalte oder ihrem Block. **Prüfen** markiert die falsch eingetragenen Felder bis zu
Ihrem nächsten Zug.

## Zu einem Rätsel zurückkehren

Schließen Sie das Fenster oder beenden Sie Navigator, solange ein Rätsel unfertig ist, kommt es beim nächsten Öffnen
von Sudoku so zurück, wie Sie es verlassen haben (mit Notizen, Zeit und allem). `F2` beginnt stattdessen ein neues.

## Bestzeiten

Für jede Schwierigkeit werden die zehn besten Zeiten aufbewahrt. Ein mit einem Tipp gelöstes Rätsel kommt nicht in
die Liste.

## Einstellungen

| Schwierigkeit | Was das Lösen verlangt |
|---|---|
| Leicht | Nur Felder, in die eine einzige Ziffer passt; mindestens 36 Ziffern vorgegeben |
| Mittel | Auch Ziffern mit nur noch einem Platz in einer Zeile, einer Spalte oder einem Block |
| Schwer | Mehr als das: Paare, Ketten oder das Ausprobieren einer Ziffer |

OK erzeugt ein neues Rätsel. Die Schwierigkeit wird in `navigator.ini` als `difficulty` unter `[plugin_sudoku]`
gespeichert.
