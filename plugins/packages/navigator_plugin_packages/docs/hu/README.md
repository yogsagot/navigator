# Csomagok

A packages bővítmény megmondja, melyik telepített csomagból származik egy fájl, és lehetővé teszi, hogy böngéssze, mit telepített egy-egy csomag. A rendszer saját csomagadatbázisát olvassa: Debianon és Ubuntun a dpkg-ét, Archon a pacmanét, Fedorán és openSUSE-n az rpm-ét.

## A Csomag oszlop

Az *Oszlopok beállítása* ablak (`Alt+K`) a részletes nézethez kínál egy *Csomag* oszlopot, kezdetben kikapcsolva: azt a csomagot, amely az adott fájlt telepítette. Azok a fájlok, amelyeket egyetlen csomag sem telepített, és azok a könyvtárak, amelyeken több csomag osztozik, nem mutatnak semmit. Az `Alt+B` (sorrend) kínálja a *csomag szerint* rendezést.

Amikor az oszlop először látható, a csomagadatbázis beolvasása a háttérben történik, ami sok csomagot tartalmazó rendszeren néhány másodpercig tart; az oszlop akkor töltődik ki, amikor ez kész. Újra csak csomagok telepítése vagy eltávolítása után olvassa be.

## A fájl csomagja

Egy fájl jobb gombos menüjében (a *Bővítmények* alatt) *A fájl csomagja* megmondja, melyik csomag telepítette a fájlt, a csomag verziójával együtt, és felajánlja, hogy a csomag összes fájlját találati listaként jelenítse meg, megtekintésre vagy másolásra; a `..` visszavisz a könyvtárba.

Olyan rendszeren, ahol a `/bin` hivatkozás a `/usr/bin` könyvtárra, a fájl megtalálható, bármelyik útvonalat sorolta is fel a kettő közül a csomagja.

## Telepített csomagok

Az `Eszközök > Kapcsolat > Telepített csomagok...` vagy a `pkg:///` cím megnyit egy panelt az összes telepített csomaggal és azok telepített méretével. Egy csomagon belül az általa telepített fájlok vannak, a könyvtáraikban, úgy, ahogy most a lemezen vannak: az `F3` megtekint egyet, az `F5` pedig kimásolja. Ott semmit sem lehet módosítani.

Ebben a panelben a jobb gombos menü (a *Bővítmények* alatt) *Ugrás a fájlhoz a lemezen* pontja oda viszi a panelt, ahol a fájl valójában van.
