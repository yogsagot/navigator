# Cron

Insticksprogrammet cron visar allt som körs enligt ett schema på den här datorn i ett och samma fönster: din egen
crontab, systemets crontabs (`/etc/crontab` och `/etc/cron.d`) och systemds timrar, både systemets och dina egna.

## Fönstret

`Verktyg > Insticksprogram > Cron-jobb och timrar...` öppnar det. Varje rad är ett jobb eller en timer, det som körs
härnäst först:

| Kolumn | Vad den visar |
|---|---|
| *Nästa* | När det körs nästa gång, uträknat från schemat (för en timer enligt systemd); `@reboot` för ett jobb som körs vid uppstart |
| *Schema* | Cron-schemat (`*/15 * * * *`, `@daily`), eller *timer* |
| *Användare* | Vem det körs som |
| *Från* | `crontab` för dina, systemfilens namn, eller timerns enhet (*(dina)* för dina egna) |
| *Kommando* | Vad som körs, eller tjänsten som en timer startar |

En rads verktygstips talar om när en timer senast kördes, och på vilken rad i vilken fil ett jobb står. Ett jobb som
inte kommer att köras igen enligt sitt schema visas nedtonat. `Ctrl+R` läser in allt igen.

## Tangenter

| Tangent | Vad den gör |
|---|---|
| `F4`, `Enter` | *Redigera*: din crontab, eller systemfilen som jobbet står i, i Navigators redigerare |
| `Ins` | *Nytt*: din crontab i redigeraren, med en rad som visar hur ett jobb skrivs |
| `F3` | *Logg*: journalen för en timers tjänst, följd i visaren (cron skriver sina jobbs utdata till systemloggen, eller skickar den med e-post) |
| `F5` | *Kör nu*: en timers tjänst startas nu; ett cron-jobbs kommando läggs på kommandoraden så att du kan läsa och köra det |

## Redigera din crontab

`F4` på ett av dina jobb (eller `Ins`) öppnar din crontab i redigeraren. När du sparar den (`F2`) installeras den med
`crontab`, och fönstret läser in den igen. Om cron vägrar ta emot den -- ett fel i ett schema -- visas vad cron sa och
ingenting ändras: rätta raden och spara igen.

Systemets crontabs öppnas som de är; att spara dem kräver root, vilket redigeraren erbjuder (*Som root*). En timer är
en systemd-enhet: redigera den i `Verktyg > Insticksprogram > Tjänster` (`F4`).
