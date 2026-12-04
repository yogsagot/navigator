# Ablakok

A fájlkezelők, a megjelenítők, a szerkesztők és az eszközök mind saját ablakban nyílnak meg az asztalon. Az
*Ablak* menü rendezi el őket.

## Munka az ablakokkal

| Billentyű | Mit tesz |
|---|---|
| `F9` | Ugrás a következő ablakra |
| `Shift+F9` | Ugrás az előző ablakra |
| `Alt+0` | Az ablakok listája |
| `Alt+Z` | Az ablak nagyítása a teljes asztalra, és vissza |
| `Ctrl+F5` | Az ablak mozgatása a nyilakkal, vagy átméretezése a `Shift` és a nyilak segítségével; az `Enter` megtartja, az `Esc` visszateszi |
| `Ctrl+F4` | Az ablak bezárása |

Az *Ablak > Mozaik* és a *Lépcsőzetes* egyszerre rendez el minden ablakot, a *Mindet bezár* pedig mindet bezárja.
Egérrel az ablakot a felső szélénél fogva lehet húzni, a jobb alsó sarkánál átméretezni, és egy ablakra kattintva
előtérbe hozni.

Minden ablaknak száma van, amely az ablaklistában látszik.

## Egy szöveg két nézete

Az *Ablak > Új nézet* vagy a *Szerkesztés > Fájl > Új nézet* második ablakot nyit az elöl lévő szerkesztő
szövegére. Mindkettő ugyanazt a szöveget mutatja: amit az egyikbe gépel, megjelenik a másikban, és közös a
visszavonási előzményük és a mentésük. Mindegyiknek saját kurzora, görgetése és blokkja van, így egy hosszú fájl
két helyén dolgozhat egyszerre.

## Műveletek a háttérben

A másolás, az áthelyezés vagy a törlés a folyamatablakában a *Háttérbe* gombbal a háttérbe küldhető. Ekkor a
menüsoron egy százalék mutatja, hol tart, egy `?` pedig azt, hogy válaszra vár. Az *Ablak > Háttérművelet*, vagy
egy kattintás a százalékra, visszahozza a folyamatablakot; ha több művelet fut, előbb felsorolja őket, a
legrégebbivel kezdve, a kurzorral egy olyanon, amely válaszra vár.

## Az asztal mentése

A *Beállítások > Asztal mentése* megőrzi a nyitott ablakokat: minden fájlkezelőt a paneljei könyvtáraival,
nézeteivel és rendezésével, minden szerkesztőt a fájljával és a helyével, minden megjelenítőt a fájljával és a
helyével, minden táblázatot a rekordjával, a faablakot, a Kötetek ablakot, a számológépet, a naptárt, és minden
ablak helyét. A *Beállítások > Asztal betöltése* bezárja a most nyitott ablakokat, és visszateszi a megőrzötteket;
az aktív panel abban a könyvtárban marad, amelyikben most van, hacsak a beállítások [Indulás](settings.md#indulás)
oldalán nincs bejelölve a *Könyvtár megőrzése*. Ha ott az *Asztal automatikus mentése* be van jelölve, az asztal
kilépéskor mentődik, és a következő indításkor visszaáll; a [parancssorban](command-line.md) megadott könyvtárak
elsőbbséget élveznek a mentettekkel szemben.

## Ablaklista

Az `Alt+0` vagy az *Ablak > Lista* felsorolja a nyitott ablakokat, az elöl lévővel kezdve.

![Az Ablakkezelő párbeszédablak négy ablakkal: egy szerkesztő, egy megjelenítő, a számológép és a fájlkezelő](shots/window-list.svg)

- Az *OK* vagy az `Enter` a kurzor alatti ablakra ugrik.
- Egy számjegy egyenesen az ilyen számú ablakra ugrik.
- A *Bezárás* bezárja a kurzor alatti ablakot. A lista nyitva marad, így többet is bezárhat.
- A *Mégse* mindent úgy hagy, ahogy van.

## Parancspaletta

Az `Alt+Shift+P` vagy a `≡` menü *Parancspaletta* menüpontja felsorol minden parancsot, amely ott érvényes, ahol
éppen van: a menük menüpontjait, köztük az aktív ablak sajátjait, és azokat a parancsokat, amelyeket csak egy
billentyű futtat. Mindegyik a billentyűjével látszik, és az, amelyik most nem futtatható, szürke.

![A parancspaletta a begépelt 'copy' szóval és a három illeszkedő paranccsal](shots/command-palette.svg)

Gépelje be egy parancs néhány betűjét sorrendben a lista szűkítéséhez. Az `Enter` futtatja a kurzor alatti
parancsot, az `Esc` bezárja a listát.
