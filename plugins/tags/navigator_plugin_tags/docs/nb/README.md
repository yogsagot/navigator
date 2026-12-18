# Tagger

Tags-utvidelsen lar deg tagge filer og mapper med dine egne ord («arbeid», «fakturaer», «å lese») og finne dem igjen
etter tagg. Taggene er de samme som KDEs Dolphin bruker: de lagres sammen med hver fil i dens utvidede attributt
`user.xdg.tags`, så en tagg som gis i Navigator vises i Dolphin og omvendt, og de følger med filen når den kopieres
eller flyttes på samme slags disk.

## Se tagger

- Et tagget navn har en `•` etter seg i panelene.
- Boksen *Kolonneoppsett* (`Alt+K`) har en kolonne *Tagger* for den detaljerte visningen, av til å begynne med, som
  viser taggene til hver fil.
- `Alt+B` (sorteringsrekkefølge) har *etter tagger*: taggede filer først, gruppert etter taggene sine, filer uten
  tagger sist.

## Tagg filer

Merk filene (eller sett markøren på én) og velg `Verktøy > Utvidelser > Tagger på filer > Tagg...`, eller *Tagger...*
i panelets høyreklikkmeny (under *Utvidelser*). Boksen viser taggene som alle filene har felles, skilt med komma.
Endre dem og trykk `Enter`:

- en tagg du legger til, legges til på hver merket fil;
- en tagg du fjerner, tas bort fra hver merket fil;
- de andre taggene på hver fil får være i fred.

Tømmer du linjen, tas de felles taggene bort. En tagg kan ikke inneholde komma.

Tagger skrives slik filattributter skrives (`Alt+E`), så en utvidelse som vokter filene dine kan nekte det, og
*Som root* tilbys der du mangler tillatelse. `Fil > Angre` (`Ctrl+Z`) setter taggene tilbake slik de var.

## Finn etter tagg

`Verktøy > Utvidelser > Tagger på filer > Finn etter tagg...` spør etter en tagg og viser hver fil og mappe under
panelets mappe som har den, uansett store eller små bokstaver (`Red` finner `red`). Listen er en søkeliste som den
*Finn fil* lager: arbeid med filene som i et hvilket som helst panel, og `..` tar deg tilbake.

## Hvor tagger virker

Bare på filer på denne datamaskinens disk, og bare der filsystemet tar vare på utvidede attributter. Linux' vanlige
filsystemer gjør det (ext4, Btrfs, XFS, og tmpfs på nyere kjerner); FAT- og exFAT-stasjoner gjør det ikke, og noen
nettverksressurser gjør det ikke. En fil der har rett og slett ingen tagger. Arkiver og eksterne paneler har heller
ingen.
