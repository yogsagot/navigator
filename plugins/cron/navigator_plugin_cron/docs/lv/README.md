# Cron

Cron spraudnis vienā logā parāda visu, kas šajā datorā tiek palaists pēc grafika: jūsu pašu crontab, sistēmas
crontab failus (`/etc/crontab` un `/etc/cron.d`) un systemd taimerus, gan sistēmas, gan jūsu.

## Logs

To atver `Rīki > Spraudņi > Cron uzdevumi un taimeri...`. Katra rinda ir uzdevums vai taimeris, pirmais tas, kas tiks
palaists visdrīzāk:

| Kolonna | Ko tā rāda |
|---|---|
| *Nākamā* | Kad tas tiks palaists nākamreiz, aprēķināts no grafika (taimerim – kā saka systemd); `@reboot` uzdevumam, kas tiek palaists, startējot sistēmu |
| *Grafiks* | Cron grafiks (`*/15 * * * *`, `@daily`) vai *taimeris* |
| *Liet* | Kā kurš lietotājs tas tiek palaists |
| *Avots* | `crontab` jūsu uzdevumiem, sistēmas faila nosaukums vai taimera vienība (jūsu pašu – *(jūsu)*) |
| *Komanda* | Kas tiek palaists, vai pakalpojums, ko taimeris startē |

Rindas padoms pasaka, kad taimeris pēdējoreiz tika palaists un kura faila kurā rindā ir uzdevums. Uzdevums, kas pēc
sava grafika vairs netiks palaists, ir parādīts blāvs. `Ctrl+R` nolasa visu vēlreiz.

## Taustiņi

| Taustiņš | Ko tas dara |
|---|---|
| `F4`, `Enter` | *Rediģēt*: jūsu crontab vai sistēmas fails, kurā ir uzdevums, Navigator redaktorā |
| `Ins` | *Jauns*: jūsu crontab redaktorā ar rindu, kas pasaka, kā uzdevumu raksta |
| `F3` | *Žurnāls*: taimera pakalpojuma žurnāls, kam skatītājs seko (cron savu uzdevumu izvadi raksta sistēmas žurnālā vai sūta pa pastu) |
| `F5` | *Palaist tagad*: taimera pakalpojums tiek startēts tagad; cron uzdevuma komanda tiek ielikta komandrindā, lai jūs to izlasītu un palaistu |

## Jūsu crontab rediģēšana

`F4` uz kāda no jūsu uzdevumiem (vai `Ins`) atver jūsu crontab redaktorā. Kad to saglabājat (`F2`), tas tiek
instalēts ar `crontab`, un logs to nolasa vēlreiz. Ja cron to nepieņem – kļūda grafikā –, tiek parādīts, ko cron
teica, un nekas nemainās: izlabojiet rindu un saglabājiet vēlreiz.

Sistēmas crontab faili atveras tādi, kādi tie ir; to saglabāšanai vajag root, ko redaktors piedāvā (*Kā root*).
Taimeris ir systemd vienība: rediģējiet to sadaļā `Rīki > Spraudņi > Pakalpojumi` (`F4`).
