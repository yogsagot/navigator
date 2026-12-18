# Upravljanje inačicama

Dodatak za upravljanje inačicama označava datoteke na pločama za radne kopije Mercuriala, Subversiona i Jujutsua, kao
što ih dodatak git označava za git. U mapi radne kopije svaka promijenjena stavka dobiva slovo iza svojeg imena, u
bojama stavki *VCS* iz `Mogućnosti > Boje`:

| Slovo | Značenje |
|---|---|
| `M` | Izmijenjeno |
| `A` | Dodano |
| `D` | Izbrisano, ili nedostaje na disku |
| `R` | Preimenovano, ili zamijenjeno |
| `U` | U sukobu |
| `?` | Nepraćeno (Mercurial i Subversion; Jujutsu prati svaku datoteku) |
| `!` | Zanemareno, kad se to zatraži u postavkama |

Mapa dobiva najjače slovo od onoga što je promijenjeno ispod nje, pa promjenu možete pratiti od vrha prema dolje.

Slova se čitaju pokretanjem `hg status`, `svn status` ili `jj diff --summary` u pozadini kad ploča čita svoju mapu:
ploča ih ne čeka, a ona se pojave trenutak kasnije. Ponovno se čitaju kad god se ploča ponovno čita (`Ctrl+R`, nakon
kopiranja, kad se datoteka spremi). U radnu kopiju ništa se ne zapisuje i ništa se ne traži od poslužitelja: stanje
Subversiona pripada samo radnoj kopiji. Jujutsu najprije zabilježi promjene radne kopije, kao što to čini svaka naredba
`jj`.

Naredba za svaku vrstu mora biti instalirana (`hg`, `svn`, `jj`); bez nje radne kopije te vrste jednostavno ne
prikazuju slova.

## Jujutsu i git zajedno

Repozitorij Jujutsua napravljen s `jj git init --colocate` ujedno je i git repozitorij, i u njemu se prikazuju slova
dodatka git. Dodatak takav repozitorij prepušta gitu, osim ako je postavljen *colocated_jj*; tada se prikazuje i slovo
Jujutsua, lijevo od gitova.

## Postavke

U `navigator.ini`, pod `[plugin_vcs]`:

| Postavka | Što radi |
|---|---|
| `mercurial`, `subversion`, `jujutsu` | Svaka vrsta uključena ili isključena (u početku sve uključene) |
| `colocated_jj` | Slova Jujutsua u repozitoriju koji je ujedno i gitov (u početku isključeno) |
| `show_ignored` | Označava zanemarene datoteke s `!` (u početku isključeno: sporije je u velikim radnim kopijama) |
