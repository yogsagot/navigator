# Mail

Pluginet mail åbner mailfiler sådan, som Navigator åbner en zip: `Enter` på en `.eml` (én besked) eller en `.mbox` (en
postkasse med mange) går ind i den. Se, hvad der er derinde, med `F3`, og kopiér vedhæftede filer ud til det andet
panel med `F5`. Intet derinde kan ændres.

## Hvad der er indeni

En `.mbox` rummer én mappe for hver besked, nummereret i den rækkefølge, beskederne står i filen, med dato og emne:
`12 2026-12-01 Faktura for november`. En `.eml` rummer de samme filer direkte.

| Fil | Hvad den er |
|---|---|
| `message.txt` | Hvem beskeden er fra og til, dato og emne og derefter beskedens tekst |
| `message.html` | Beskedens HTML-udgave, når den har en (`F3` viser den gengivet) |
| `message.eml` | Beskeden, som den står i filen, med alle headere |
| Hver vedhæftet fil | Under sit eget navn. To vedhæftede filer med samme navn nummereres (`data (2).csv`); en uden navn hedder `attachment-N` |
| En videresendt besked | Som `Subject.eml`, som `Enter` på sin side går ind i |

## Andre mailfiler

En mailfil uden en af disse filtypenavne – Thunderbirds `Inbox`, en enkelt fil fra en Maildir – åbnes med `Ctrl+PgDn`
(`Fil > Arkiv > Åbn arkiv`) på den.

En stor postkasse læses én gang, når den åbnes, under en boks, som `Esc` stopper.

## Indstillinger

`[plugin_mail] enter_opens_mail` i `navigator.ini` (slået til fra start): slået fra åbner `Enter` på en `.eml` eller
`.mbox` filen som enhver anden fil, i dit mailprogram; `Ctrl+PgDn` går stadig ind i den. Det træder i kraft ved næste
start.
