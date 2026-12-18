# Versijų valdymas

Versijų valdymo papildinys skydeliuose žymi Mercurial, Subversion ir Jujutsu darbinių kopijų failus taip, kaip git
papildinys žymi juos git. Darbinės kopijos kataloge kiekvienas pakeistas įrašas po pavadinimo gauna raidę, nuspalvintą
`Parinktys > Spalvos` įrašų *VCS* spalvomis:

| Raidė | Reikšmė |
|---|---|
| `M` | Pakeistas |
| `A` | Pridėtas |
| `D` | Ištrintas arba dingęs iš disko |
| `R` | Pervadintas arba pakeistas kitu |
| `U` | Konfliktas |
| `?` | Nesekamas (Mercurial ir Subversion; Jujutsu seka kiekvieną failą) |
| `!` | Ignoruojamas, jei to paprašyta nustatymuose |

Katalogas gauna stipriausią raidę iš to, kas po juo pakeista, todėl pakeitimą galima sekti žemyn nuo viršaus.

Raidės nuskaitomos fone paleidžiant `hg status`, `svn status` arba `jj diff --summary`, kai skydelis skaito savo
katalogą: skydelis jų nelaukia, ir jos atsiranda po akimirkos. Jos nuskaitomos iš naujo kaskart, kai iš naujo
nuskaitomas skydelis (`Ctrl+R`, po kopijavimo, išsaugojus failą). Į darbinę kopiją nieko nerašoma ir serverio nieko
neklausiama: Subversion būsena priklauso tik darbinei kopijai. Jujutsu pirmiausia užfiksuoja darbinės kopijos
pakeitimus, kaip tai daro kiekviena `jj` komanda.

Kiekvienos rūšies komanda turi būti įdiegta (`hg`, `svn`, `jj`); be jos tos rūšies darbinės kopijos tiesiog nerodo
raidžių.

## Jujutsu ir git kartu

Jujutsu saugykla, sukurta su `jj git init --colocate`, yra ir git saugykla, ir joje rodomos git papildinio raidės.
Papildinys tokią saugyklą palieka git, nebent nustatytas *colocated_jj*; tada rodoma ir Jujutsu raidė, kairėje nuo
git raidės.

## Nustatymai

Faile `navigator.ini`, skyriuje `[plugin_vcs]`:

| Nustatymas | Ką daro |
|---|---|
| `mercurial`, `subversion`, `jujutsu` | Kiekviena rūšis įjungta arba išjungta (iš pradžių visos įjungtos) |
| `colocated_jj` | Jujutsu raidės saugykloje, kuri yra ir git saugykla (iš pradžių išjungtas) |
| `show_ignored` | Žymėti ignoruojamus failus `!` (iš pradžių išjungtas: didelėse darbinėse kopijose tai lėčiau) |
