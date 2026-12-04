# Kommandolinjen og konsollen

Under panelerne er der en kommandolinje, og bag vinduerne er der en konsol: en terminal, hvor din shell kører.

## Kommandolinjen

Alt, hvad du skriver, mens et panel har tastaturet, går til kommandolinjen. `Enter` kører den i shellen, i det
aktive paneles mappe, og outputtet vises i konsollen.

![Kommandolinjen med 'cat s' skrevet og listen over de to navne, der fuldfører den](shots/completion.svg)

| Tast | Hvad den gør |
|---|---|
| `Enter` | Kører kommandoen |
| `Ctrl+Enter` | Sætter navnet på filen under markøren ind på linjen |
| `Ctrl+E`, `Ctrl+X` | Henter den forrige og den næste kommando |
| `Tab` | Fuldfører det ord, der skrives, når linjen har tekst |
| `Esc` | Rydder linjen |

Mens linjen har tekst, redigerer `Left`, `Right`, `Home` og `End` den. `Enter` på et program i et panel kører det.

Efter en kommando læser panelerne deres mapper igen, og det aktive panel følger shellen, hvis kommandoen
skiftede mappe.

## Konsollen

`Ctrl+O` skjuler vinduerne og viser konsollen; `Ctrl+O` igen bringer dem tilbage. Mens vinduerne er skjult,
går tasterne til shellen eller til det program, der kører i den.

![Konsollen: to kommandoer skrevet ved shellens prompt, ls -l og git status --short, med deres output, og kommandolinjen nederst](shots/console.svg)

`Shift+PgUp` og `Shift+PgDn` ruller tilbage gennem det, konsollen har vist, og `Shift+Up` og `Shift+Down`
ruller en linje ad gangen.

Mens et program kører i konsollen, får det alle taster, også `F1` og `F10`; forlad først programmet på dets egen
måde.

## En kommando i et vindue

En kommando kan køre i et vindue for sig ved siden af panelerne i stedet for på konsollen. Begynd kommandolinjen
med `&`, eller tryk på `Shift+Enter` i stedet for `Enter`.

![Et fjernskal i et vindue med titlen ssh backup@files.example.org: serverens velkomst og en df-kommando med dens output](shots/command-window.svg)

Programmet i vinduet får alle taster undtagen dem, der bringer et andet vindue frem. Når det slutter,
beholder vinduet sit output, og titlen fortæller, hvordan det endte; `Esc` eller `Enter` lukker det. Hvis du lukker
vinduet, mens programmet kører, afsluttes programmet.

*Værktøjer > Fjernskal* åbner i et sådant vindue et skal på en server, i en container eller på en enhed.

## Kør en kommando

*Fil > Kør systemkommando* beder om en kommando på en linje, der deler kommandolinjens historik.

- *I et vindue* kører den i et vindue for sig og ikke på konsollen.
- *Zoomet* åbner det vindue over hele skrivebordet.
- *Modal* holder tastaturet i det vindue, til det lukkes.

## Kommandohistorik

`Alt+F8` eller *Værktøjer > Kommandohistorik* viser de kommandoer, du har skrevet, med den nyeste sidst.

![Boksen Kommandohistorik: seks kommandoer, den første markeret som bevaret, og knapperne Kør, Indsæt, Redigér, Kill og Annuller](shots/command-history.svg)

- *Kør* eller `Enter` kører kommandoen under markøren.
- *Indsæt* sætter den på kommandolinjen uden at køre den.
- *Redigér* ændrer den i en boks; den ændrede kommando bliver den nyeste.
- *Kill* eller `Del` fjerner den fra historikken.

Det, du skriver på listen, går til linjen *Filter* over den, og listen viser kun de kommandoer, der indeholder teksten, uanset store og små bogstaver; `Esc` rydder den, og det gør *X* ved siden af den også.

*Værktøjer > Uskarp historiksøgning*, `Alt+Shift+F8`, søger med `fzf` i de kommandoer, der er skrevet her og i shellen.

## Filhistorikker

`Alt+PgDn` viser de tidligere viste filer og `Alt+PgUp` de tidligere redigerede filer; de hedder *Visningshistorik* og
*Redigeringshistorik* i menuen *Værktøjer*. *Åbn* åbner filen under markøren igen, og *Slet post*
fjerner den fra listen.
