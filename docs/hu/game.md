# A játék

Az `Alt+F9` vagy a `≡` menü *Játékok > Tetris és Pentix* menüpontja megnyitja a játékot: alakzatok hullanak egy pohárba, és a megtelt
sor eltűnik. Két stílusa van: a Tetris hét alakzattal és a Pentix huszonhéttel.

![A Navigator játéka: a pohár alján alakzatokkal és egy hulló alakzattal, a pontszám és a gombok](shots/game.svg)

## Billentyűk

| Billentyű | Mit csinál |
|---|---|
| `Left` vagy `Home` | Az alakzatot balra mozgatja |
| `Right` vagy `PgUp` | Az alakzatot jobbra mozgatja |
| `Up` | Elforgatja az alakzatot |
| `Down` vagy `Space` | Leejti az alakzatot |
| `F2` | Új játékot kezd |
| `F3` | Szünetelteti a játékot, majd folytatja |
| `F4` | Megmutatja a Top 10 listát |
| `F5` | Beállítja a játékot: a kezdőszintet, a stílust és az előnézetet |
| `Gray +` | Emeli a szintet |
| `Gray *` | Megjeleníti vagy elrejti a következő alakzatot |
| `Esc` | Bezárja a játékot |

A játék magától szünetel, amikor másik ablakra vált.

## A Top 10

Ha egy játék olyan pontszámmal ér véget, amely bekerül a Top 10-be, a játék megkérdezi, milyen néven vegye fel a
listára. Név nélkül vagy a *Mégse* gombbal a *Névtelen* néven kerül fel. Minden stílusnak saját listája van.

## Beállítás

Az `F5` vagy a *Beáll.* gomb beállítja a játékot.

- A *Szint* az a szint, amelyen a játék kezdődik, *1 - Baba* és *10 - Diliház* között. Az alakzatok minden
  szinten gyorsabban hullanak.
- A *Stílus* lehet *Klasszikus tetris* vagy *Pentix*.
- Az *Elem előnézete* a pohár mellett megmutatja a következő alakzatot.
