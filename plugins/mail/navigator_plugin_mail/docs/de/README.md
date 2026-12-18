# Mail

Das Plugin mail öffnet Mail-Dateien so, wie Navigator ein zip öffnet: `Enter` auf einer `.eml` (eine Nachricht) oder
einer `.mbox` (ein Postfach mit vielen) geht hinein. Mit `F3` sehen Sie an, was darin ist, und mit `F5` kopieren Sie
Anhänge hinaus ins andere Panel. Nichts darin lässt sich ändern.

## Was darin ist

Eine `.mbox` enthält für jede Nachricht ein Verzeichnis, nummeriert in der Reihenfolge, in der die Nachrichten in der
Datei stehen, mit Datum und Betreff: `12 2026-12-01 Rechnung für November`. Eine `.eml` enthält dieselben Dateien
direkt.

| Datei | Was sie ist |
|---|---|
| `message.txt` | Von wem und an wen die Nachricht ist, Datum und Betreff, dann ihr Text |
| `message.html` | Die HTML-Fassung der Nachricht, sofern sie eine hat (`F3` zeigt sie aufbereitet) |
| `message.eml` | Die Nachricht so, wie sie in der Datei steht, samt allen Kopfzeilen |
| Jeder Anhang | Unter seinem eigenen Namen. Zwei Anhänge mit demselben Namen werden nummeriert (`data (2).csv`); einer ohne Namen heißt `attachment-N` |
| Eine weitergeleitete Nachricht | Als `Subject.eml`, in die `Enter` ihrerseits hineingeht |

## Andere Mail-Dateien

Eine Mail-Datei ohne eine dieser Endungen – Thunderbirds `Inbox`, eine einzelne Datei eines Maildir – wird mit
`Ctrl+PgDn` (`Datei > Archiv > Archiv öffnen`) auf ihr geöffnet.

Ein großes Postfach wird beim Öffnen einmal gelesen, unter einem Fenster, das `Esc` abbricht.

## Einstellungen

`[plugin_mail] enter_opens_mail` in `navigator.ini` (anfangs eingeschaltet): ausgeschaltet öffnet `Enter` auf einer
`.eml` oder `.mbox` die Datei wie jede andere, in Ihrem Mailprogramm; `Ctrl+PgDn` geht weiterhin hinein. Die Änderung
wirkt ab dem nächsten Start.
