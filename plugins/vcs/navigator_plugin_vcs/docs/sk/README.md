# Správa verzií

Zásuvný modul správy verzií označuje súbory v paneloch pre pracovné kópie Mercurial, Subversion a Jujutsu tak, ako ich
zásuvný modul git označuje pre git. V adresári pracovnej kópie dostane každá zmenená položka za svojím názvom písmeno vo
farbách položiek *VCS* z `Možnosti > Farby`:

| Písmeno | Význam |
|---|---|
| `M` | Zmenený |
| `A` | Pridaný |
| `D` | Odstránený alebo chýbajúci na disku |
| `R` | Premenovaný alebo nahradený |
| `U` | V konflikte |
| `?` | Nesledovaný (Mercurial a Subversion; Jujutsu sleduje každý súbor) |
| `!` | Ignorovaný, keď je to žiadané v nastaveniach |

Adresár dostane najsilnejšie písmeno z toho, čo sa pod ním zmenilo, takže zmenu môžete sledovať zhora nadol.

Písmená sa načítajú spustením `hg status`, `svn status` alebo `jj diff --summary` na pozadí, keď panel načítava svoj
adresár: panel na ne nečaká a objavia sa o chvíľu neskôr. Znova sa načítajú vždy, keď sa načíta panel (`Ctrl+R`, po
kopírovaní, keď sa uloží súbor). Do pracovnej kópie sa nič nezapisuje a od servera sa nič nežiada: stav Subversion
pochádza len z pracovnej kópie. Jujutsu najprv zaznamená zmeny pracovnej kópie, ako to robí každý príkaz `jj`.

Príkaz pre každý druh musí byť nainštalovaný (`hg`, `svn`, `jj`); bez neho pracovné kópie toho druhu jednoducho
neukazujú žiadne písmená.

## Jujutsu a git spolu

Repozitár Jujutsu vytvorený pomocou `jj git init --colocate` je zároveň repozitárom gitu a zobrazujú sa v ňom písmená
zásuvného modulu git. Zásuvný modul taký repozitár prenecháva gitu, pokiaľ nie je nastavené *colocated_jj*; vtedy sa
zobrazí aj písmeno Jujutsu, naľavo od písmena gitu.

## Nastavenia

V `navigator.ini` pod `[plugin_vcs]`:

| Nastavenie | Čo robí |
|---|---|
| `mercurial`, `subversion`, `jujutsu` | Každý druh zapnutý alebo vypnutý (na začiatku všetky zapnuté) |
| `colocated_jj` | Písmená Jujutsu v repozitári, ktorý je zároveň repozitárom gitu (na začiatku vypnuté) |
| `show_ignored` | Označiť ignorované súbory písmenom `!` (na začiatku vypnuté: vo veľkých pracovných kópiách je to pomalšie) |
