# E-post

Mail-utvidelsen åpner e-postfiler slik Navigator åpner en zip: `Enter` på en `.eml` (én melding) eller en `.mbox` (en
postkasse med mange) går inn i den. Se hva som er der med `F3`, og kopier vedlegg ut til det andre panelet med `F5`.
Ingenting inni kan endres.

## Hva som er inni

En `.mbox` har én mappe for hver melding, nummerert i den rekkefølgen meldingene står i filen, med dato og emne:
`12 2026-12-01 Faktura for november`. En `.eml` har de samme filene direkte.

| Fil | Hva den er |
|---|---|
| `message.txt` | Hvem den er fra og til, dato og emne, deretter meldingens tekst |
| `message.html` | HTML-versjonen av meldingen, når den har en (`F3` viser den gjengitt) |
| `message.eml` | Meldingen slik den står i filen, med alle hoder |
| Hvert vedlegg | Under sitt eget navn. To vedlegg med samme navn nummereres (`data (2).csv`); et uten navn kalles `attachment-N` |
| En videresendt melding | Som `Subject.eml`, som `Enter` i sin tur går inn i |

## Andre e-postfiler

En e-postfil uten en av disse filendelsene – Thunderbirds `Inbox`, en enkelt fil fra en Maildir – åpnes med
`Ctrl+PgDn` (`Fil > Arkiv > Åpne arkiv`) på den.

En stor postkasse leses én gang når den åpnes, under en boks som `Esc` stopper.

## Innstillinger

`[plugin_mail] enter_opens_mail` i `navigator.ini` (på i begynnelsen): er den slått av, åpner `Enter` på en `.eml`
eller `.mbox` filen som enhver annen fil, i e-postprogrammet ditt; `Ctrl+PgDn` går fortsatt inn. Endringen trer i kraft
ved neste oppstart.
