# Assistent

Das Plugin assistant bittet Claude, das KI-Modell von Anthropic, Dateien zu erklären, einen Shell-Befehl für das zu
schreiben, was Sie beschreiben, und Commit-Nachrichten zu schreiben. Es sendet nur dann etwas, wenn Sie einen seiner
Befehle wählen, und vor der ersten Anfrage einer Sitzung sagt es, was es sendet.

Sie brauchen einen API-Schlüssel von Anthropic aus der Claude Console (`console.anthropic.com`). Setzen Sie ihn in
`Optionen > Einstellungen > Assistent` mit *API-Schlüssel...* oder in der Umgebungsvariablen `ANTHROPIC_API_KEY`. Ist
das Kommandozeilenwerkzeug von Anthropic angemeldet (`ant auth login`), wird es verwendet, wenn kein Schlüssel gesetzt
ist. Anfragen werden dem Konto des Schlüssels berechnet.

## Befehle

| Befehl | Wo | Was er tut |
|---|---|---|
| *Diese Datei erklären* | `Extras > Plugins > Assistent`, das Kontextmenü einer Datei (unter *Plugins*) | Sendet die Datei unter dem Cursor und öffnet Claudes Erklärung im Betrachter: was die Datei ist, wie sie aufgebaut ist, was auffällt |
| *Diese Datei zusammenfassen* | Ebenda | Das Wesentliche der Datei in wenigen Sätzen und ihre Hauptpunkte |
| *Befehl aus Beschreibung...* | `Extras > Plugins > Assistent` | Fragt, was der Befehl tun soll, und setzt den Befehl, den Claude schreibt, in die Befehlszeile, mit einer Notiz, was er tut. **Er wird nicht ausgeführt**: Lesen Sie ihn, ändern Sie ihn bei Bedarf und drücken Sie selbst `Enter` |
| *Nachricht vorschlagen (Assistent)...* | Das Commit-Fenster des Git-Plugins, Menü `Git` | Sendet das Vorgemerkte (`git diff --cached`) und setzt die Nachricht, die Claude schreibt, in die Nachrichtenzeile. Bearbeiten Sie sie, bevor Sie committen |

Die Antworten auf *Erklären* und *Zusammenfassen* sind Markdown-Seiten, die im Cache-Verzeichnis von Navigator abgelegt
werden; so können Sie sie über `Ansichtsverlauf` wieder öffnen.

## Was gesendet wird

- *Erklären* und *Zusammenfassen*: der Name der Datei und ihr Text. Bei einer Datei, die größer ist als die Grenze in
  den Einstellungen (anfangs 256 KiB), wird nachgefragt: Sie können ihren ersten Teil senden oder nichts.
  Binärdateien werden nicht gesendet.
- *Befehl aus Beschreibung*: was Sie eingegeben haben, der Pfad des Verzeichnisses im aktiven Panel, der Name Ihrer
  Shell und Ihres Betriebssystems. Keine Dateinamen und keine Dateiinhalte.
- *Nachricht vorschlagen*: die vorgemerkten Änderungen, bis zur selben Grenze.

Die erste Anfrage jeder Navigator-Sitzung fragt vor dem Senden nach und nennt, was gesendet wird und an welches Modell.
Nichts wird gesendet, wenn Navigator startet, wenn ein Verzeichnis gelesen wird oder wenn Sie eine Datei ansehen.

Verweigert das Modell die Antwort, wird Ihnen das gesagt. Mit Opus und Sonnet trägt die Anfrage den serverseitigen
Fallback von Anthropic: Lehnt ein Modell aus Sicherheitsgründen ab, antwortet stattdessen ein anderes, das Anthropic
wählt, innerhalb derselben Anfrage.

## Einstellungen

`Optionen > Einstellungen > Assistent`:

| Einstellung | Was sie tut |
|---|---|
| *Modell* | Claude Opus 5.5 (das leistungsfähigste, anfangs), Sonnet 5.5 (schneller, zum halben Preis) oder Haiku 5.5 (das schnellste und günstigste) |
| *Aufwand* | Wie viel das Modell nachdenkt, bevor es antwortet. Anfangs *Mittel*; *Hoch* ist langsamer und kostet mehr, *Niedrig* ist schneller |
| *Höchstens gesendet von einer Datei* | Die Grenze, ab der bei einer Datei nachgefragt wird, in KiB |
| *Vor der ersten Anfrage einer Sitzung fragen* | Ist es aus, wird nichts gefragt, außer eine Datei ist zu groß |
| *API-Schlüssel...* | Setzt den Schlüssel; er liegt im Schlüsselbund der Arbeitsumgebung, wenn *Im Schlüsselbund speichern* angekreuzt ist, sonst als Klartext in `navigator.ini`. Ein leerer Schlüssel entfernt ihn. Die Zeile daneben sagt, woher der verwendete Schlüssel stammt |
