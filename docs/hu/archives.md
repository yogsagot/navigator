# Archívumok

A Navigator az archívumot könyvtárként mutatja: egy zip- vagy tar-fájlon az `Enter` belép, a benne lévő fájlok pedig
ugyanúgy megtekinthetők és kimásolhatók, mint bármely más fájl. Ez az oldal az archívumok megnyitásáról,
létrehozásáról és kibontásáról szól.

## Archívum megnyitása

![Egy panelen részletes nézetben megnyitott zip-fájl: könyvtárai és fájljai méretükkel, tömörített méretükkel, arányukkal és dátumukkal, valamint a kurzor alatti fájl tömörített mérete és aránya](shots/open-archive.svg)

Egy archívumon az `Enter` vagy a `Ctrl+PgDn` belép; a legfelső szinten a `..` visszavisz. Az `Enter` a neve alapján
ismeri fel az archívumot: `.zip`, `.tar.gz`, `.7z`, `.deb` és hasonlók. A *Fájl > Archívum > Archívum megnyitása*
vagy a `Ctrl+PgDn` a nevétől függetlenül archívumként nyitja meg a kurzor alatti fájlt; így lehet belenézni egy
statikus könyvtárba (`.a`) vagy egy AppImage-be, amelyet az `Enter` futtatna. Ha a beállítások [Fájlpanelek](settings.md#fájlpanelek)
oldalán az *ENTER megnyitja az archívumot* nincs bejelölve, csak a `Ctrl+PgDn` teszi ezt.

Belül az `F5` kimásolja a fájlokat. Ahol a formátum módosítható, ott az `F8` fájlokat töröl, és fájlok be is
másolhatók. A részletes nézet minden fájlnál mutatja a tömörített méretet és a tömörítés mértékét.

| Formátum | Amire szüksége van | Módosítható |
|---|---|---|
| ZIP, TAR, valamint gzippel, bzip2-vel vagy xz-vel tömörített TAR | Semmi | Igen |
| Egyetlen fájl gzippel, bzip2-vel, xz-vel vagy lzmával tömörítve | Semmi | Csak az az egy fájl |
| TAR vagy egyetlen fájl zstd-vel tömörítve | A `zstd` program, a Python 3.14 előtt | Igen; egyetlen fájl esetén csak az a fájl |
| 7Z | 7-Zip (`7z`, `7zz` vagy `7za`) | Igen |
| RAR | `unrar`, vagy a 7-Zip `7z` vagy `7zz` programja | Csak a RARLAB `rar` programjával |
| Debian- és RPM-csomagok, CPIO, statikus könyvtárak (`.a`) | Semmi | Nem |
| SquashFS-képfájlok és AppImage-ek | `unsquashfs`, a squashfs-tools csomagból | Nem |

Ha egy program hiányzik, az `Enter` megmondja, melyiket kell telepíteni, ahelyett hogy futtatná a fájlt. A jelszóval
védett archívum bekéri a jelszót.

## Archívum tesztelése

A *Fájl > Archívum > Archívum tesztelése* archívumon belül végigolvassa és ellenőrzi a kijelölt fájlokat, vagy az
egész archívumot, ha a kurzor a `..` soron áll, és nincs semmi megjelölve. A hibás fájlokat megnevezi. A
[Fájlok kibontása](#fájlok-kibontása) párbeszédablak *Csak teszt* beállítása ugyanezt teszi kívülről.

## Archívum létrehozása

A `Shift+F1` vagy a *Fájl > Archívum > Archívum létrehozása* a kijelölést egy új archívumba csomagolja.

![Az Archívum létrehozása párbeszédablak: az archívum neve, típusa, a tömörítés és három beállítás](shots/create-archive.svg)

- Az *Archiválás ide* az archívum neve. A sor a másik panel könyvtárával nyílik meg; a könyvtár nélküli név az
  aktuális könyvtárban hozza létre az archívumot. A *Fa* fából választja ki a könyvtárat. Ha az archívum már létezik,
  rákérdez, hogy hozzáadjon-e vagy lecserélje.
- Az *Archívum típusa* a formátumot választja ki. A név végződése követi a típust, és egy végződés beírása kiválasztja
  a típust. Az a típus, amelyhez nem telepített program kell, szürke, és a gombok feletti sor megmondja, melyik.
- A *Tömörítés* időt cserél méretre, a *Nincs* fokozattól az *Ultra* fokozatig. Azok a szintek, amelyek egy
  formátumban nincsenek, szürkék; egy sima TAR-nak egy sincs.
- A *Jelszó* titkosítja az archívumot. ZIP és 7Z esetén érhető el, ha a 7-Zip telepítve van, valamint RAR esetén.
  Másodszor is be kell írnia.

Beállítások:

- Az *Utak tárolása* megőrzi az archívumban minden fájl könyvtárait, nem csak a nevét.
- A *Fájlok áthelyezése* törli a fájlokat, amint bekerültek az archívumba.
- A *Hivatk. követése* azt csomagolja be, amire a hivatkozás mutat, nem magát a hivatkozást.

## Fájlok kibontása

![A Fájlok kibontása párbeszédablak: hová bontson ki, a bejelölt Kibontás útvonalakkal, a Csak teszt, valamint az OK, Mégse, Fa és Súgó gombok](shots/extract.svg)

Egy archívumon a `Shift+F2` vagy a *Fájl > Archívum > Archívum kibontása* a megadott könyvtárba bontja ki. Archívumon
belül a *Kibontás ide* a kijelölést bontja ki.

- A *Kibontás útvonalakkal* létrehozza az archívum könyvtárait. Nélküle minden fájl közvetlenül a célkönyvtárba
  kerül.
- A *Csak teszt* hibákra ellenőrzi az archívumot, és semmit sem ír.

A *Fa* fából választja ki a célkönyvtárat.
