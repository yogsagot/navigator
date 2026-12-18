# Versjonskontroll

Versjonskontroll-utvidelsen merker filer i panelene for arbeidskopier fra Mercurial, Subversion og Jujutsu, slik
git-utvidelsen merker dem for git. I en mappe i en arbeidskopi får hver endret oppføring en bokstav etter navnet, i
fargene til *VCS*-oppføringene i `Alternativer > Farger`:

| Bokstav | Betydning |
|---|---|
| `M` | Endret |
| `A` | Lagt til |
| `D` | Slettet, eller mangler på disken |
| `R` | Omdøpt, eller erstattet |
| `U` | I konflikt |
| `?` | Ikke sporet (Mercurial og Subversion; Jujutsu sporer hver fil) |
| `!` | Ignorert, når det er bedt om i innstillingene |

En mappe får den sterkeste bokstaven blant det som er endret under den, så du kan følge en endring nedover fra toppen.

Bokstavene leses ved å kjøre `hg status`, `svn status` eller `jj diff --summary` i bakgrunnen når panelet leser mappen
sin: panelet venter ikke på dem, og de dukker opp et øyeblikk senere. De leses på nytt hver gang panelet gjør det
(`Ctrl+R`, etter en kopiering, når en fil lagres). Ingenting skrives til arbeidskopien, og ingenting spørres fra en
server: Subversions status er arbeidskopiens alene. Jujutsu registrerer først endringene i arbeidskopien, slik hver
`jj`-kommando gjør.

Kommandoen for hver type må være installert (`hg`, `svn`, `jj`); uten den viser arbeidskopier av den typen rett og
slett ingen bokstaver.

## Jujutsu og git sammen

Et Jujutsu-repository laget med `jj git init --colocate` er også et git-repository, og git-utvidelsens bokstaver vises
der. Utvidelsen overlater et slikt repository til git med mindre *colocated_jj* er satt, og da vises Jujutsus bokstav
også, til venstre for gits.

## Innstillinger

I `navigator.ini`, under `[plugin_vcs]`:

| Innstilling | Hva den gjør |
|---|---|
| `mercurial`, `subversion`, `jujutsu` | Hver type på eller av (alle på i begynnelsen) |
| `colocated_jj` | Jujutsus bokstaver i et repository som også er gits (av i begynnelsen) |
| `show_ignored` | Merk ignorerte filer med `!` (av i begynnelsen: det er tregere i store arbeidskopier) |
