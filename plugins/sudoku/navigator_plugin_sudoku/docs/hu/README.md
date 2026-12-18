# Sudoku

Töltse ki a rácsot úgy, hogy minden sorban, minden oszlopban és minden 3 × 3-as blokkban az 1–9 számjegyek
mindegyike pontosan egyszer szerepeljen. Válassza a `≡ > Játékok > Sudoku` menüpontot. Minden feladvány frissen
készül, és pontosan egy megoldása van.

## Játék

| Billentyű | Mit csinál |
|---|---|
| Nyilak | Mozgatják a kurzort (a szélen túl átfordul a másik oldalra) |
| `1`–`9` | Beírja a számjegyet; ugyanaz a számjegy újra törli |
| `Del`, `Backspace`, `0` | Kiüríti a mezőt |
| `Ins`, `P` | Ceruza mód be vagy ki: a számjegyek ekkor jegyzetek lesznek |
| `Alt+1`–`Alt+9` | Jegyzet, bármelyik módban |
| `F3` | Tipp |
| `F6` | Ellenőrzés |
| `Ctrl+Z`, `Alt+Backspace` / `Ctrl+Y` | Visszavonás / ismétlés |
| `F2` | Új feladvány |
| `F4` | A legjobb idők |
| `F5` | Beállítások |
| `Esc` | Bezárja az ablakot |

Egy kattintás kiválaszt egy mezőt. A feladvány saját számjegyei félkövérek, és nem módosíthatók. Az a számjegy,
amely ütközik egy másikkal a sorában, oszlopában vagy blokkjában, pirossal jelenik meg, és minden olyan mező meg van
jelölve, amely a kurzor alatti számjegyet tartalmazza.

**Jegyzetek**: kis számjegyek egy mezőben (legfeljebb három látszik; a rács alatti sor a kurzor alatti mező összes
jegyzetét felsorolja). Egy beírt számjegy kikerül a körülötte lévő jegyzetekből.

A **Tipp** kitölt egy mezőt, és megmondja, miért: az egyetlen számjegy, amely beleillik, vagy egy számjegy
egyetlen megmaradt helye a sorában, oszlopában vagy blokkjában. Az **Ellenőrzés** megjelöli a hibásan beírt
mezőket, a következő lépéséig.

## Visszatérés egy feladványhoz

Ha befejezetlen feladvánnyal bezárja az ablakot vagy kilép a Navigatorból, a feladvány úgy tér vissza, ahogy
hagyta (jegyzetekkel, idővel, mindennel), amikor legközelebb megnyitja a Sudokut. Az `F2` ehelyett újat kezd.

## Legjobb idők

Minden nehézséghez a tíz legjobb idő marad meg. Tipp segítségével megoldott feladvány nem kerül a ranglistára.

## Beállítások

| Nehézség | Mi kell a megoldásához |
|---|---|
| Könnyű | Csak olyan mezők, amelyekbe egyetlen számjegy illik; legalább 36 megadott számjegy |
| Közepes | Olyan számjegyek is, amelyeknek egy hely maradt egy sorban, oszlopban vagy blokkban |
| Nehéz | Ennél több: párok, láncok vagy egy számjegy kipróbálása |

Az OK új feladványt készít. A `navigator.ini` fájlban, a `[plugin_sudoku]` alatt tárolódik `difficulty` néven.
