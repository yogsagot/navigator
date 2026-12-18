# Verziókezelés

A verziókezelő bővítmény a Mercurial, Subversion és Jujutsu munkapéldányok fájljait jelöli meg a panelekben, ahogyan a
git bővítmény a gitéit. Egy munkapéldány könyvtárában minden megváltozott bejegyzés egy betűt kap a neve után, a
`Beállítások > Színek` *VCS* bejegyzéseinek színeiben:

| Betű | Jelentés |
|---|---|
| `M` | Módosult |
| `A` | Hozzáadva |
| `D` | Törölve, vagy hiányzik a lemezről |
| `R` | Átnevezve, vagy lecserélve |
| `U` | Ütközésben |
| `?` | Követetlen (Mercurial és Subversion; a Jujutsu minden fájlt követ) |
| `!` | Figyelmen kívül hagyva, ha ezt a beállítások kérik |

Egy könyvtár az alatta változott dolgok legerősebb betűjét kapja, így egy változást fentről lefelé követhet.

A betűket a `hg status`, `svn status` vagy `jj diff --summary` háttérben való futtatása olvassa be, amikor a panel
beolvassa a könyvtárát: a panel nem várja meg őket, és egy pillanattal később jelennek meg. Újra beolvasásra kerülnek,
valahányszor a panel újraolvasódik (`Ctrl+R`, másolás után, fájl mentésekor). A munkapéldányba semmi nem íródik, és
semmilyen kiszolgálóhoz nem fordul: a Subversion állapota csak a munkapéldányé. A Jujutsu először rögzíti a
munkapéldány változásait, ahogyan minden `jj` parancs teszi.

Minden fajtához telepítve kell lennie a parancsnak (`hg`, `svn`, `jj`); nélküle az adott fajta munkapéldányai egyszerűen
nem mutatnak betűket.

## A Jujutsu és a git együtt

A `jj git init --colocate` paranccsal létrehozott Jujutsu-tároló egyben git-tároló is, és ott a git bővítmény betűi
jelennek meg. A bővítmény az ilyen tárolót a gitre hagyja, hacsak a *colocated_jj* nincs beállítva; ekkor a Jujutsu
betűje is megjelenik, a gitétől balra.

## Beállítások

A `navigator.ini` fájlban, a `[plugin_vcs]` alatt:

| Beállítás | Mit csinál |
|---|---|
| `mercurial`, `subversion`, `jujutsu` | Mindegyik fajta be- vagy kikapcsolva (kezdetben mind be) |
| `colocated_jj` | A Jujutsu betűi egy olyan tárolóban, amely a gité is (kezdetben ki) |
| `show_ignored` | A figyelmen kívül hagyott fájlok jelölése `!` jellel (kezdetben ki: nagy munkapéldányokban lassabb) |
