# Cron

Cron-pluginet viser i ét vindue alt, hvad der kører efter en tidsplan på denne computer: din egen crontab, systemets
crontabs (`/etc/crontab` og `/etc/cron.d`) og systemd's timere, både systemets og dine egne.

## Vinduet

`Værktøjer > Plugins > Cron-job og timere...` åbner det. Hver række er et job eller en timer, den der kører først
øverst:

| Kolonne | Hvad den viser |
|---|---|
| *Næste* | Hvornår den kører næste gang, beregnet ud fra tidsplanen (for en timer sådan som systemd siger); `@reboot` for et job, der kører ved opstart |
| *Tidsplan* | Cron-tidsplanen (`*/15 * * * *`, `@daily`) eller *timer* |
| *Bruger* | Hvem den kører som |
| *Fra* | `crontab` for dine, navnet på systemfilen eller timerens enhed (*(dine)* for dine egne) |
| *Kommando* | Hvad der kører, eller den tjeneste en timer starter |

En rækkes værktøjstip fortæller, hvornår en timer sidst kørte, og på hvilken linje i hvilken fil et job står. Et job,
der ikke kører igen efter sin tidsplan, er nedtonet. `Ctrl+R` læser alt igen.

## Taster

| Tast | Hvad den gør |
|---|---|
| `F4`, `Enter` | *Redigér*: din crontab, eller den systemfil jobbet står i, i Navigators editor |
| `Ins` | *Nyt*: din crontab i editoren med en linje, der viser, hvordan et job skrives |
| `F3` | *Log*: journalen for en timers tjeneste, fulgt i fremviseren (cron skriver sine jobs' output i systemloggen eller sender det med mail) |
| `F5` | *Kør nu*: en timers tjeneste startes med det samme; et cron-jobs kommando sættes på kommandolinjen, så du kan læse den og køre den |

## Redigering af din crontab

`F4` på et af dine job (eller `Ins`) åbner din crontab i editoren. Når du gemmer den (`F2`), installeres den med
`crontab`, og vinduet læser den igen. Hvis cron afviser den -- en fejl i en tidsplan --, vises det, cron sagde, og
intet ændres: ret linjen og gem igen.

Systemets crontabs åbnes, som de er; at gemme dem kræver root, hvilket editoren tilbyder (*Som root*). En timer er en
systemd-enhed: redigér den i `Værktøjer > Plugins > Tjenester` (`F4`).
