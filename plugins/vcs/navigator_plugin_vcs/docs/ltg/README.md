# Verseju kontrole

Verseju kontrolis spraudnis paneļūs atzeimej Mercurial, Subversion i Jujutsu dorba kopeju failus tai pat, kai git
spraudnis jūs atzeimej git. Dorba kopejis direktorejā kotram maineitam īrokstam aiz nūsaukuma ir burts
`Īstatejumi > Kruosys` *VCS* kruosuos:

| Burts | Nūzeime |
|---|---|
| `M` | Maineits |
| `A` | Pīvīnuots |
| `D` | Dzāsts voi diskā tryukst |
| `R` | Puorsaukts voi aizstuots |
| `U` | Konfliktā |
| `?` | Naizsekuots (Mercurial i Subversion; Jujutsu izsek kotru failu) |
| `!` | Ignorāts, ja tys prasīts īstatejumūs |

Direktoreja daboj stypruokū burtu nu tuo, kas zam juos maineits, tod izmainai var sekuot zemyn nu augšys.

Burtus nūlosa, fonā palaižūt `hg status`, `svn status` voi `jj diff --summary`, kod paneļs nūlosa sovu direktoreju:
paneļs jūs nagaida, i tī pasaruoda mirkli vēļuok. Jūs nūlosa nu jauna kotru reizi, kod nu jauna tik nūlaseits paneļs
(`Ctrl+R`, piec kopēšonys, kod tik saglobuots fails). Dorba kopejā nikas natik rakstāts, i serverim nikas naprosa:
Subversion statuss ir tik dorba kopejis. Jujutsu vyspyrms īrakstoj dorba kopejis izmainis, kai tū dora kotra `jj`
komanda.

Kotra veida komandai juobyun instaleitai (`hg`, `svn`, `jj`); bez juos ituo veida dorba kopejis vīnkuorši naruoda
burtu.

## Jujutsu i git kūpā

Jujutsu repozitoreja, kas izveiduota ar `jj git init --colocate`, ir ari git repozitoreja, i tymā radzami git
spraudņa burti. Spraudnis taidu repozitoreju atstuoj git, ja vīn nav īstateits *colocated_jj*; tod ruoda ari Jujutsu
burtu, pa kreisi nu git burta.

## Īstatejumi

Failā `navigator.ini`, sadaļā `[plugin_vcs]`:

| Īstatejums | Kū tys dora |
|---|---|
| `mercurial`, `subversion`, `jujutsu` | Kotrs veids īslāgts voi izslāgts (suokumā vysi īslāgti) |
| `colocated_jj` | Jujutsu burti repozitorejā, kura ir ari git repozitoreja (suokumā izslāgts) |
| `show_ignored` | Atzeimēt ignorātūs failus ar `!` (suokumā izslāgts: leluos dorba kopejuos tys ir lānuok) |
