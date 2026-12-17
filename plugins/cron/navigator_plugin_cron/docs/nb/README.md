# Cron

Cron-utvidelsen viser alt som kjører etter en tidsplan på denne datamaskinen i ett vindu: din egen crontab, systemets
crontab-filer (`/etc/crontab` og `/etc/cron.d`) og systemds timere, både systemets og dine egne.

## Vinduet

`Verktøy > Utvidelser > Cron-jobber og timere...` åpner det. Hver rad er en jobb eller en timer, med den som kjører
først øverst:

| Kolonne | Hva den viser |
|---|---|
| *Neste* | Når den kjører neste gang, regnet ut fra tidsplanen (for en timer slik systemd oppgir det); `@reboot` for en jobb som kjører ved oppstart |
| *Tidsplan* | Cron-tidsplanen (`*/15 * * * *`, `@daily`), eller *timer* |
| *Bruker* | Hvem den kjører som |
| *Fra* | `crontab` for dine, navnet på systemfilen, eller timerens enhet (*(dine)* for dine egne) |
| *Kommando* | Hva som kjører, eller tjenesten en timer starter |

Verktøytipset til en rad forteller når en timer sist kjørte, og hvilken linje i hvilken fil en jobb står på. En jobb
som ikke vil kjøre igjen etter tidsplanen sin, vises nedtonet. `Ctrl+R` leser alt på nytt.

## Taster

| Tast | Hva den gjør |
|---|---|
| `F4`, `Enter` | *Rediger*: din crontab, eller systemfilen jobben står i, i Navigators redigerer |
| `Ins` | *Nytt*: din crontab i redigereren, med en linje som forklarer hvordan en jobb skrives |
| `F3` | *Logg*: journalen til en timers tjeneste, fulgt i visningen (cron skriver utdata fra jobbene sine til systemloggen, eller sender dem som e-post) |
| `F5` | *Kjør nå*: en timers tjeneste startes nå; en cron-jobbs kommando settes på kommandolinjen, slik at du kan lese den og kjøre den |

## Redigere din crontab

`F4` på en av jobbene dine (eller `Ins`) åpner din crontab i redigereren. Når du lagrer den (`F2`), installeres den med
`crontab`, og vinduet leser den på nytt. Hvis cron avviser den -- en feil i en tidsplan -- vises det cron sa, og ingenting
endres: rett linjen og lagre igjen.

Systemets crontab-filer åpnes som de er; å lagre dem krever root, som redigereren tilbyr (*Som root*). En timer er en
systemd-enhet: rediger den i `Verktøy > Utvidelser > Tjenester` (`F4`).
