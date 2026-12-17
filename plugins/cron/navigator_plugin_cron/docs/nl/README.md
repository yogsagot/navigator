# Cron

De cron-plugin toont alles wat op deze computer volgens een planning draait in één venster: uw eigen crontab, de
crontabs van het systeem (`/etc/crontab` en `/etc/cron.d`) en de timers van systemd, die van het systeem en uw eigen.

## Het venster

`Hulpmiddelen > Plugins > Cron-taken en timers...` opent het. Elke rij is een taak of een timer, met wat het eerst
draait bovenaan:

| Kolom | Wat hij toont |
|---|---|
| *Volgende* | Wanneer het de volgende keer draait, berekend uit de planning (voor een timer zoals systemd het zegt); `@reboot` voor een taak die bij het opstarten draait |
| *Planning* | De cron-planning (`*/15 * * * *`, `@daily`), of *timer* |
| *Gebruiker* | Als wie het draait |
| *Bron* | `crontab` voor de uwe, de naam van het systeembestand, of de unit van de timer (*(van u)* voor uw eigen) |
| *Opdracht* | Wat er draait, of de service die een timer start |

De tooltip van een rij zegt wanneer een timer het laatst heeft gedraaid, en op welke regel van welk bestand een taak
staat. Een taak die volgens zijn planning niet meer zal draaien, wordt gedimd getoond. `Ctrl+R` leest alles opnieuw.

## Toetsen

| Toets | Wat hij doet |
|---|---|
| `F4`, `Enter` | *Bewerken*: uw crontab, of het systeembestand waarin de taak staat, in de editor van Navigator |
| `Ins` | *Nieuw*: uw crontab in de editor, met een regel die zegt hoe een taak wordt geschreven |
| `F3` | *Log*: het journaal van de service van een timer, gevolgd in de viewer (cron schrijft de uitvoer van zijn taken naar het systeemlogboek, of mailt die) |
| `F5` | *Nu uitvoeren*: de service van een timer wordt nu gestart; de opdracht van een cron-taak wordt op de opdrachtregel gezet, zodat u die kunt lezen en uitvoeren |

## Uw crontab bewerken

`F4` op een van uw taken (of `Ins`) opent uw crontab in de editor. Wanneer u hem opslaat (`F2`), wordt hij met
`crontab` geïnstalleerd en leest het venster hem opnieuw. Als cron hem weigert -- een fout in een planning -- wordt
getoond wat cron zei en verandert er niets: verbeter de regel en sla opnieuw op.

De crontabs van het systeem openen zoals ze zijn; opslaan vraagt om root, wat de editor aanbiedt (*Als root*). Een
timer is een systemd-unit: bewerk hem in `Hulpmiddelen > Plugins > Services` (`F4`).
