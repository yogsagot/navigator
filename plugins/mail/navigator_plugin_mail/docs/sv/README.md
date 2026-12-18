# E-post

Insticksprogrammet mail öppnar e-postfiler på samma sätt som Navigator öppnar en zip: `Enter` på en `.eml` (ett
meddelande) eller en `.mbox` (en brevlåda med många) går in i den. Titta på det som finns där med `F3`, och kopiera ut
bilagor till den andra panelen med `F5`. Ingenting där inne kan ändras.

## Vad som finns inuti

En `.mbox` innehåller en katalog för varje meddelande, numrerad i den ordning de ligger i filen, med datum och
ämne: `12 2026-12-01 Faktura för november`. En `.eml` innehåller samma filer direkt.

| Fil | Vad det är |
|---|---|
| `message.txt` | Vem det är från och till, datum och ämne, sedan meddelandets text |
| `message.html` | Meddelandets HTML-version, när det har en (`F3` visar den med layout) |
| `message.eml` | Meddelandet som det ligger i filen, med alla huvuden |
| Varje bilaga | Under sitt eget namn. Två bilagor med samma namn numreras (`data (2).csv`); en utan namn heter `attachment-N` |
| Ett vidarebefordrat meddelande | Som `Subject.eml`, som `Enter` i sin tur går in i |

## Andra e-postfiler

En e-postfil utan någon av dessa filändelser (Thunderbirds `Inbox`, en enskild fil i en Maildir) öppnas med
`Ctrl+PgDn` (`Fil > Arkiv > Öppna arkiv`) på den.

En stor brevlåda läses en gång när den öppnas, under en ruta som `Esc` stoppar.

## Inställningar

`[plugin_mail] enter_opens_mail` i `navigator.ini` (på från början): när den är av öppnar `Enter` på en `.eml` eller
`.mbox` den som vilken annan fil som helst, i ditt e-postprogram; `Ctrl+PgDn` går fortfarande in i den. Ändringen gäller
från nästa start.
