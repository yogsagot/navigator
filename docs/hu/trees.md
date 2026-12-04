# Könyvtárfák

A fa a könyvtárakat mutatja, a bennük lévőket alattuk, beljebb húzva.

| Billentyű | Mit tesz |
|---|---|
| `Up`, `Down` | A kurzor mozgatása |
| `Right` | A könyvtár kinyitása és belépés |
| `Left` | Ugrás arra a könyvtárra, amelyben van |
| `+`, `-` vagy `Space` | A könyvtár kinyitása vagy becsukása |
| `*` | Minden könyvtár kinyitása |
| `Enter` | A könyvtár kiválasztása |
| `Ctrl+S` | Keresés: gépelje be egy név elejét; a `/` a megtalált könyvtáron belül folytatja |

A fa akkor mutatja a rejtett könyvtárakat, ha a panel is mutatja őket (`Ctrl+H`).

## A fa a panel mellett

A `Ctrl+T` a nem aktív panel helyére fát tesz. A fa követi az aktív panelt, és a panel is követi a fát: ha a
kurzor egy könyvtáron áll meg a fában, a panel azt a könyvtárat mutatja. Ha a beállítások
[Fájlpanelek](settings.md#fájlpanelek) oldalán az *Automatikus könyvtárváltás* nincs bejelölve, ezt csak az
`Enter` teszi.

![A könyvtárfa egy panel helyén, alatta a könyvtár útvonala és a fájljai megszámolva](shots/tree-panel.svg)

## Könyvtárváltás

Az `Alt+T` egy párbeszédablakban nyit meg egy fát, amelyből az aktív panel könyvtára választható. Az *Új kvt.* a
kurzor alatti könyvtárban hoz létre egy könyvtárat, a *Frissítés* pedig újraolvassa a fát.

![A Könyvtár választása párbeszédablak: bal oldalon a fa, a kurzor az src-n, jobb oldalon a gombjai](shots/change-directory.svg)

## A faablak

![A Könyvtárfa ablak: a projekt könyvtárai, az src kinyitva és a kurzor alatt, alul a benne lévő fájlok száma és mérete](shots/tree-window.svg)

A *Lemez > Könyvtárfa* a fát saját ablakban nyitja meg az asztalon, amely nyitva marad, miközben máshol dolgozik.
Az `Enter` egy könyvtáron oda küldi az aktív fájlkezelő aktív paneljét. Az ablaknak saját *Fa* menüje van a
*Frissítés* (`Ctrl+R`), a *Gyorskeresés* (`Ctrl+S`) és a *Bezárás* paranccsal; az `Esc` is bezárja.

## Könyvtárméretek

A *Lemez > Könyvtárméretek* felméri az aktív panel könyvtárát, és méret szerint sorolja fel, ami benne van, így
látható, mi foglalja a helyet.

![A Könyvtárméretek ablak: minden bejegyzés mérete, a részesedése sávként és hány bejegyzést tartalmaz, a legnagyobb elöl](shots/directory-sizes.svg)

| Billentyű | Mit tesz |
|---|---|
| `Enter`, `Right` | Belépés egy könyvtárba |
| `Backspace`, `Left` | Visszalépés |
| `Ctrl+N`, `Ctrl+S`, `Ctrl+E` | Rendezés név, méret, bejegyzések száma szerint; ismét megfordítja |
| `Ctrl+A` | Váltás a tartalom mérete és a lemezen elfoglalt hely között |
| `F8`, `Del` | Törlés, mint egy panelen |
| `Ctrl+R` | Újramérés |
