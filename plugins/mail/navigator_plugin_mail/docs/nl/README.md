# E-mail

De mail-plugin opent mailbestanden zoals Navigator een zip opent: `Enter` op een `.eml` (één bericht) of een `.mbox`
(een postvak met vele) gaat erin. Bekijk wat erin staat met `F3`, en kopieer bijlagen naar het andere paneel met `F5`.
Niets erin kan worden gewijzigd.

## Wat erin staat

Een `.mbox` bevat een map voor elk bericht, genummerd in de volgorde waarin de berichten in het bestand staan, met de
datum en het onderwerp: `12 2026-12-01 Factuur voor november`. Een `.eml` bevat dezelfde bestanden rechtstreeks.

| Bestand | Wat het is |
|---|---|
| `message.txt` | Van wie het is en aan wie, de datum en het onderwerp, daarna de tekst van het bericht |
| `message.html` | De HTML-versie van het bericht, als het er een heeft (`F3` toont die opgemaakt) |
| `message.eml` | Het bericht zoals het in het bestand staat, met alle headers |
| Elke bijlage | Onder haar eigen naam. Twee bijlagen met dezelfde naam worden genummerd (`data (2).csv`); een zonder naam heet `attachment-N` |
| Een doorgestuurd bericht | Als `Subject.eml`, waar `Enter` op zijn beurt in gaat |

## Andere mailbestanden

Een mailbestand zonder een van deze extensies – het `Inbox` van Thunderbird, een los bestand uit een Maildir – wordt
geopend met `Ctrl+PgDn` (`Bestand > Archief > Archief openen`) erop.

Een groot postvak wordt één keer gelezen bij het openen, onder een venster dat `Esc` stopt.

## Instellingen

`[plugin_mail] enter_opens_mail` in `navigator.ini` (aanvankelijk aan): staat het uit, dan opent `Enter` op een `.eml`
of `.mbox` het bestand zoals elk ander bestand, in uw mailprogramma; `Ctrl+PgDn` gaat er nog steeds in. Het werkt
vanaf de volgende start.
