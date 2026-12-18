# Nadzor različic

Vtičnik za nadzor različic označuje datoteke na ploščah za delovne kopije Mercurial, Subversion in Jujutsu, tako kot
jih vtičnik git označuje za git. V mapi delovne kopije dobi vsak spremenjen vnos za svojim imenom črko v barvah vnosov
*VCS* v `Možnosti > Barve`:

| Črka | Pomen |
|---|---|
| `M` | Spremenjena |
| `A` | Dodana |
| `D` | Izbrisana ali manjka na disku |
| `R` | Preimenovana ali zamenjana |
| `U` | V sporu |
| `?` | Nesledena (Mercurial in Subversion; Jujutsu sledi vsaki datoteki) |
| `!` | Prezrta, kadar je to zahtevano v nastavitvah |

Mapa dobi najmočnejšo črko tega, kar je pod njo spremenjeno, zato lahko spremembo sledite od vrha navzdol.

Črke se preberejo z zagonom `hg status`, `svn status` ali `jj diff --summary` v ozadju, ko plošča bere svojo mapo:
plošča nanje ne čaka, in prikažejo se trenutek pozneje. Znova se preberejo vsakič, ko se prebere plošča (`Ctrl+R`, po
kopiranju, ko se datoteka shrani). V delovno kopijo se ne zapiše nič in od strežnika se ne zahteva nič: stanje
Subversion je stanje same delovne kopije. Jujutsu najprej zabeleži spremembe delovne kopije, kot to stori vsak ukaz
`jj`.

Ukaz za vsako vrsto mora biti nameščen (`hg`, `svn`, `jj`); brez njega delovne kopije te vrste preprosto ne
prikazujejo črk.

## Jujutsu in git skupaj

Skladišče Jujutsu, narejeno z `jj git init --colocate`, je hkrati skladišče git, in v njem se prikazujejo črke vtičnika
git. Vtičnik tako skladišče prepusti gitu, razen če je nastavljeno *colocated_jj*; takrat se prikaže tudi črka
Jujutsu, levo od črke gita.

## Nastavitve

V `navigator.ini`, pod `[plugin_vcs]`:

| Nastavitev | Kaj naredi |
|---|---|
| `mercurial`, `subversion`, `jujutsu` | Vsaka vrsta vklopljena ali izklopljena (na začetku vse vklopljene) |
| `colocated_jj` | Črke Jujutsu v skladišču, ki je hkrati skladišče gita (na začetku izklopljeno) |
| `show_ignored` | Prezrte datoteke označi z `!` (na začetku izklopljeno: v velikih delovnih kopijah je počasneje) |
