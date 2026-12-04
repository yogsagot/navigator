# Kommandolinjen og konsollen

Under panelene er en kommandolinje, og bak vinduene er en konsoll: en terminal der skallet ditt kjører.

## Kommandolinjen

Alt du skriver mens et panel har tastaturet, går til kommandolinjen. `Enter` kjører den i skallet, i det aktive
panelets mappe, og utdataene vises i konsollen.

![Kommandolinjen med «cat s» skrevet og listen over de to navnene som fullfører den](shots/completion.svg)

| Tast | Hva den gjør |
|---|---|
| `Enter` | Kjører kommandoen |
| `Ctrl+Enter` | Setter navnet på filen under markøren på linjen |
| `Ctrl+E`, `Ctrl+X` | Henter frem forrige og neste kommando |
| `Tab` | Fullfører ordet som skrives, når linjen har tekst |
| `Esc` | Tømmer linjen |

Mens linjen har tekst, redigerer `Left`, `Right`, `Home` og `End` den. `Enter` på et program i et panel kjører det.

Etter en kommando leser panelene mappene sine på nytt, og det aktive panelet følger skallet hvis kommandoen
byttet mappe.

## Konsollen

`Ctrl+O` skjuler vinduene og viser konsollen; `Ctrl+O` igjen henter dem tilbake. Mens vinduene er skjult, går
tastene til skallet, eller til programmet som kjører i det.

![Konsollen: to kommandoer skrevet ved skallets ledetekst, ls -l og git status --short, med utdataene, og kommandolinjen nederst](shots/console.svg)

`Shift+PgUp` og `Shift+PgDn` ruller tilbake gjennom det konsollen har vist, og `Shift+Up` og `Shift+Down` ruller
én linje.

Mens et program kjører i konsollen, får det alle taster, også `F1` og `F10`; avslutt programmet på dets egen måte
først.

## En kommando i et vindu

En kommando kan kjøre i et eget vindu ved siden av panelene, i stedet for på konsollen. Begynn kommandolinjen
med `&`, eller trykk `Shift+Enter` i stedet for `Enter`.

![Et eksternt skall i et vindu med tittelen ssh backup@files.example.org: tjenerens hilsen og en df-kommando med utdata](shots/command-window.svg)

Programmet i vinduet får alle taster unntatt dem som henter frem et annet vindu. Når det avsluttes, beholder
vinduet utdataene, og tittelen sier hvordan det endte; `Esc` eller `Enter` lukker det. Hvis du lukker vinduet
mens programmet kjører, avsluttes programmet.

*Verktøy > Eksternt skall* åpner et skall på en tjener, i en beholder eller på en enhet i et slikt vindu.

## Kjør en kommando

*Fil > Kjør systemkommando* ber om en kommando på en linje som deler historikk med kommandolinjen.

- *I et vindu* kjører den i et eget vindu, ikke på konsollen.
- *Zoomet* åpner vinduet over hele skrivebordet.
- *Modal* beholder tastaturet i vinduet til det lukkes.

## Kommandohistorikk

`Alt+F8`, eller *Verktøy > Kommandohistorikk*, lister kommandoene du har skrevet, den nyeste sist.

![Boksen Kommandohistorikk: seks kommandoer, den første merket som beholdt, og knappene Kjør, Sett inn, Rediger, Kill og Avbryt](shots/command-history.svg)

- *Kjør*, eller `Enter`, kjører kommandoen under markøren.
- *Sett inn* legger den på kommandolinjen uten å kjøre den.
- *Rediger* endrer den i en boks; den endrede kommandoen blir den nyeste.
- *Kill*, eller `Del`, fjerner den fra historikken.

Det du skriver på listen, går til linjen *Filter* over den, og listen viser bare kommandoene som inneholder
teksten, uavhengig av store og små bokstaver; `Esc` tømmer den, og *X* ved siden av gjør det også.

*Verktøy > Fuzzy-historikksøk*, `Alt+Shift+F8`, søker i kommandoene som er skrevet her og i skallet med `fzf`.

## Filhistorikk

`Alt+PgDn` lister filene som er vist tidligere og `Alt+PgUp` filene som er redigert tidligere; de heter
*Visningshistorikk* og *Redigeringshistorikk* i menyen *Verktøy*. *Åpne* åpner filen under markøren på nytt, og
*Slett oppføring* fjerner den fra listen.
