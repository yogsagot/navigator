# Versionsstyring

Versionsstyringspluginnet markerer filer i panelerne for arbejdskopier fra Mercurial, Subversion og Jujutsu, sådan som
git-pluginnet markerer dem for git. I en mappe i en arbejdskopi får hvert ændret punkt et bogstav efter sit navn, i
farverne fra *VCS*-punkterne i `Valg > Farver`:

| Bogstav | Betydning |
|---|---|
| `M` | Ændret |
| `A` | Tilføjet |
| `D` | Slettet eller mangler på disken |
| `R` | Omdøbt eller erstattet |
| `U` | I konflikt |
| `?` | Ikke sporet (Mercurial og Subversion; Jujutsu sporer hver fil) |
| `!` | Ignoreret, når det er valgt i indstillingerne |

En mappe får det stærkeste bogstav blandt det, der er ændret under den, så man kan følge en ændring ned fra toppen.

Bogstaverne læses ved at køre `hg status`, `svn status` eller `jj diff --summary` i baggrunden, når panelet læser sin
mappe: panelet venter ikke på dem, og de dukker op et øjeblik senere. De læses igen, hver gang panelet bliver det
(`Ctrl+R`, efter en kopiering, når en fil gemmes). Intet skrives til arbejdskopien, og ingen server bliver spurgt:
Subversions status er arbejdskopiens alene. Jujutsu registrerer først arbejdskopiens ændringer, som enhver `jj`-kommando
gør.

Kommandoen for hver slags skal være installeret (`hg`, `svn`, `jj`); uden den viser den slags arbejdskopier ganske enkelt
ingen bogstaver.

## Jujutsu og git sammen

Et Jujutsu-repository oprettet med `jj git init --colocate` er også et git-repository, og git-pluginnets bogstaver
vises der. Pluginnet overlader et sådant repository til git, medmindre *colocated_jj* er slået til; så vises Jujutsus
bogstav også, til venstre for gits.

## Indstillinger

I `navigator.ini`, under `[plugin_vcs]`:

| Indstilling | Hvad den gør |
|---|---|
| `mercurial`, `subversion`, `jujutsu` | Hver slags til eller fra (alle slået til fra start) |
| `colocated_jj` | Jujutsus bogstaver i et repository, der også er et git-repository (slået fra fra start) |
| `show_ignored` | Markér ignorerede filer med `!` (slået fra fra start: det er langsommere i store arbejdskopier) |
