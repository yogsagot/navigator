# Navigator súgó

A Navigator a DOS Navigator kétpaneles fájlkezelő újraalkotása modern terminálokra. Ezek az oldalak a kézikönyvét
alkotják: ugyanezeket a fájlokat mutatja az `F1` a Navigatoron belül.

## Első lépések

A képernyő tetején a menüsor van, alatta két [fájlpanel](panels.md), azok alatt a [parancssor](console.md), az
alsó sorban pedig a billentyűsor, amely megmondja, mit tesznek a funkcióbillentyűk. Ha a terminál jelzi, az `Alt`,
`Ctrl` vagy `Shift` lenyomva tartásakor a billentyűsor azt mutatja, mit tesznek a billentyűk ezzel együtt.

| Billentyű | Mit tesz |
|---|---|
| `Tab` | Váltás a panelek között |
| `Enter` | Belépés egy könyvtárba vagy egy fájl megnyitása |
| `F3`, `F4` | A fájl [megtekintése](viewer.md) vagy [szerkesztése](editor.md) |
| `F5`, `F6` | [Másolás, illetve átnevezés és áthelyezés](file-operations.md#másolás-és-áthelyezés) |
| `F7` | Könyvtár létrehozása |
| `F8` | Törlés |
| `F10` | A menü megnyitása |
| `Ctrl+O` | Az ablakok mögötti [konzol](console.md) megjelenítése |
| `Alt+X` | Kilépés |
| `F1` | Súgó ahhoz, amit éppen csinál; lásd [Súgó a súgóhoz](help.md) |

Minden parancs megtalálható a menükben, mellette a billentyűjével. Az `Alt+Shift+P` a neve egy részének
begépelésével keres meg egy parancsot.

![A menüsor alatt megnyitott Fájl menü, minden parancs mellett a billentyűjével](shots/file-menu.svg)

## Tartalom

Fájlok és könyvtárak:

- [Panelek](panels.md): mozgás, nézetek, rendezés, jelölés, az információs panel, oszlopok, a szűrő, fájlok és
  ismétlődések keresése, listafájlok
- [Fájlműveletek](file-operations.md): másolás és áthelyezés, átnevezés, törlés, visszavonás, attribútumok,
  hivatkozások, darabolás és egyesítés, UU, ellenőrzőösszegek, szöveg átalakítása, megnyitás más
  alkalmazással, nyomtatás
- [Archívumok](archives.md): a formátumok, megnyitás, tesztelés, archívum létrehozása és kibontás belőle
- [Összehasonlítás](compare.md): könyvtárak, a szinkronizálási ablak, két fájl
- [Könyvtárfák](trees.md): a fa a panel mellett, könyvtárváltás, a faablak
- [Helyek a lemezen kívül](drives.md): archívumok, kiszolgálók, konténerek, kötetek, lemezképek, a Kuka
- [Munka rootként](as-root.md): amihez nincs jogosultsága, és a root-hozzáférés
- [Kapcsolatok](connections.md): a kapcsolatkezelő, jelszavak, gazdagépkulcsok, porttovábbítások, mentett
  kapcsolatok
- [Könyvjelzők](bookmarks.md): a lista és billentyűi

Fájlok megtekintése és módosítása:

- [A megjelenítő](viewer.md): billentyűi, fájl megnyitása, oldalak, PDF-ek és képek, keresés, sorok szűrése, az
  adatfa, táblázatok
- [A szerkesztő](editor.md): billentyűi, fájl megnyitása, blokkok, keresés és csere, ugrás egy sorra, margók,
  szintaxiskiemelés
- [Makrók](macros.md): rögzített billentyűk és a szerkesztő makrói

Munka a Navigatorral:

- [A parancssor és a konzol](console.md): parancsok futtatása, parancsablakok, az előzmények
- [A Navigator indítása](command-line.md): a `nav` parancs kapcsolói
- [Ablakok](windows.md): mozgás az ablakok között, egy szöveg két nézete, műveletek a háttérben, az asztal mentése,
  az ablaklista, a parancspaletta
- [Párbeszédablakok](dialogs.md): billentyűik és egy fájl kiválasztása
- [Másolás és beillesztés](clipboard.md): a billentyűk, a vágólap eszközei, és hogy az egyes terminálok mit
  tesznek velük
- [Beállítások](settings.md): a Beállítások > Beállítások minden oldala
- [Billentyűk és színek](customizing.md): billentyűkiosztás, egy téma színei
- [A felhasználói menü és a fájltársítások](user-menu.md)
- [Bővítmények](plugins.md): engedélyezésük, tiltásuk, telepítésük és eltávolításuk, a katalógus, `nav plugin`

Eszközök:

- [A számológép](calculator.md): négy arca, kifejezések és billentyűk
- [Segédprogramok](utilities.md): a környezet, a
  rendszerinformációk, a naptár, a karaktertábla, a SmartPad, a rendszermenü
- [A játék](game.md): billentyűi, a Top Ten, a beállítása

- [Súgó a súgóhoz](help.md): súgó ott, ahol éppen van, és ennek az ablaknak a billentyűi
