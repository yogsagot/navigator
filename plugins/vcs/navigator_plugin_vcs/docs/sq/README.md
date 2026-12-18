# Kontrolli i versioneve

Shtojca e kontrollit të versioneve shënon skedarët në panele për kopjet e punës Mercurial, Subversion dhe Jujutsu, ashtu
siç i shënon shtojca git për git. Në një dosje të një kopjeje pune, çdo zë i ndryshuar merr një shkronjë pas emrit të
vet, me ngjyrat e zërave *VCS* te `Opsione > Ngjyrat`:

| Shkronja | Kuptimi |
|---|---|
| `M` | I ndryshuar |
| `A` | I shtuar |
| `D` | I fshirë, ose që mungon në disk |
| `R` | I riemërtuar, ose i zëvendësuar |
| `U` | Në konflikt |
| `?` | I pandjekur (Mercurial dhe Subversion; Jujutsu ndjek çdo skedar) |
| `!` | I shpërfillur, kur kjo kërkohet te cilësimet |

Një dosje merr shkronjën më të fortë të asaj që ka ndryshuar brenda saj, kështu që një ndryshim mund ta ndiqni nga lart
poshtë.

Shkronjat lexohen duke ekzekutuar `hg status`, `svn status` ose `jj diff --summary` në sfond kur paneli lexon dosjen e
vet: paneli nuk i pret, dhe ato shfaqen një çast më vonë. Ato lexohen sërish sa herë që lexohet paneli (`Ctrl+R`, pas
një kopjimi, kur ruhet një skedar). Asgjë nuk shkruhet në kopjen e punës dhe asgjë nuk i kërkohet një serveri: gjendja e
Subversion është vetëm ajo e kopjes së punës. Jujutsu i regjistron fillimisht ndryshimet e kopjes së punës, siç bën çdo
komandë `jj`.

Komanda për çdo lloj duhet të jetë e instaluar (`hg`, `svn`, `jj`); pa të, kopjet e punës të atij lloji thjesht nuk
tregojnë shkronja.

## Jujutsu dhe git bashkë

Një depo Jujutsu e krijuar me `jj git init --colocate` është edhe depo git, dhe aty shfaqen shkronjat e shtojcës git.
Shtojca ia lë një depo të tillë git-it, përveç kur është vendosur *colocated_jj*: atëherë shfaqet edhe shkronja e
Jujutsu, në të majtë të asaj të git-it.

## Cilësimet

Në `navigator.ini`, nën `[plugin_vcs]`:

| Cilësimi | Çfarë bën |
|---|---|
| `mercurial`, `subversion`, `jujutsu` | Çdo lloj i ndezur ose i fikur (të gjitha të ndezura në fillim) |
| `colocated_jj` | Shkronjat e Jujutsu në një depo që është edhe e git-it (i fikur në fillim) |
| `show_ignored` | Shëno skedarët e shpërfillur me `!` (i fikur në fillim: është më i ngadaltë në kopje të mëdha pune) |
