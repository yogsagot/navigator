# Címkék

A címkék bővítménnyel saját szavakkal („munka”, „számlák”, „elolvasandó”) címkézheti fel a fájlokat és könyvtárakat,
és címke szerint újra megtalálhatja őket. A címkék ugyanazok, amelyeket a KDE Dolphinja használ: minden fájl mellett,
annak `user.xdg.tags` kiterjesztett attribútumában tárolódnak, így a Navigatorban adott címke megjelenik a Dolphinban,
és fordítva, és a címkék a fájllal együtt utaznak, amikor azonos fajtájú lemezre másolják vagy áthelyezik.

## A címkék megjelenítése

- A címkézett név után egy `•` áll a panelekben.
- Az *Oszlopok beállítása* ablakban (`Alt+K`) van egy *Címkék...* oszlop a részletes nézethez, kezdetben kikapcsolva,
  amely felsorolja minden fájl címkéit.
- Az `Alt+B` (sorrend) kínálja a *címkék szerint* rendezést: elöl a címkézett fájlok, címkéik szerint csoportosítva, a
  címke nélküliek a végén.

## Címkézés

Jelölje ki a fájlokat (vagy vigye a kurzort egyre), és válassza az `Eszközök > Bővítmények > Címkék > Címkézés...`
pontot, vagy a *Címkék...* tételt a panel jobb gombos menüjében (a *Bővítmények* alatt). Az ablak a fájlok közös címkéit
mutatja, vesszővel elválasztva. Módosítsa őket, és nyomja meg az `Enter` billentyűt:

- a hozzáadott címke minden kijelölt fájlra rákerül;
- az eltávolított címke minden kijelölt fájlról lekerül;
- az egyes fájlok többi címkéje változatlan marad.

A sor kiürítése eltávolítja a közös címkéket. A címke nem tartalmazhat vesszőt.

A címkék ugyanúgy íródnak, mint a fájlattribútumok (`Alt+E`), így egy, a fájljait védő bővítmény megtagadhatja az
írást, és ahol nincs jogosultsága, ott a program felkínálja a *Rootként* lehetőséget. A `Fájl > Visszavonás` (`Ctrl+Z`)
visszaállítja a címkéket az előző állapotukra.

## Keresés címke szerint

Az `Eszközök > Bővítmények > Címkék > Keresés címke szerint...` bekér egy címkét, és felsorol minden olyan fájlt és
könyvtárat a panel könyvtára alatt, amelyen ez a címke van, kis- és nagybetűtől függetlenül (a `Red` megtalálja a
`red` címkét is). A lista egy keresési találati lista: dolgozzon a fájlokkal, mint bármely panelen, a `..` pedig
visszaviszi.

## Hol működnek a címkék

Csak a számítógép saját lemezén lévő fájlokon, és csak ott, ahol a fájlrendszer tárolja a kiterjesztett attribútumokat.
A Linux szokásos fájlrendszerei ilyenek (ext4, Btrfs, XFS, valamint a tmpfs újabb kerneleken); a FAT és exFAT meghajtók
nem, és egyes hálózati megosztások sem. Az ott lévő fájlnak egyszerűen nincs címkéje. Az archívumoknak és a távoli
paneleknek sincs.
