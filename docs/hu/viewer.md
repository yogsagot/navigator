# A megjelenítő

Az `F3` megmutatja a kurzor alatti fájlt, anélkül hogy megváltoztatná. Azonnal megnyílik, akármekkora is a fájl.

![A megjelenítő egy Python-fájlon, színezett szöveggel; az alsó kereten a fájlon belüli hely](shots/viewer.svg)

## Billentyűk

| Billentyű | Mit csinál |
|---|---|
| `Up`, `Down`, `PgUp`, `PgDn` | Görgetés |
| `F2` | A hosszú sorok tördelése, vagy a tördelés megszüntetése |
| `F4` | Váltás a szöveges, a hexa és a nyers (dump) mód között |
| `F5` | Ugrás egy címre |
| `F6` | A karakterszűrő módosítása |
| `F7` | Keresés; a `Shift+F7` újra keres, a `Ctrl+F7` visszafelé |
| `Shift+F3` | Egy Markdown-, HTML- vagy hasonló fájl megjelenítése formázva, illetve forrásként |
| `Shift+F4` | A fájl szerkesztése |
| `Shift+F5` | A fájl mentése más néven |
| `Shift+F6` | A szöveg olvasásához használt kódolás kiválasztása |
| `Ctrl+T` | Egy növekvő fájl végének követése |
| `Ctrl+G` | Csak az egy adott szöveggel egyező sorok mutatása |
| `Alt+PgDn` | A korábban megtekintett fájlok listája |
| `Esc`, `F3` | A megjelenítő bezárása |

![Ugyanaz a fájl hexa módban: az eltolás, a bájtok és az általuk jelölt karakterek](shots/viewer-hex.svg)

Ugyanezek a parancsok a *Megtekintés* menüben is megtalálhatók, amely a menüsoron van, amíg egy megjelenítő nyitva
van.

Hexa módban a bájtok módosíthatók: gépeljen hexadecimális számjegyeket föléjük, vagy nyomja meg a `Tab` billentyűt,
és gépeljen karaktereket. A `Shift+F2` a fájlba írja a módosításokat.

## Fájl megnyitása

| Billentyű vagy menüpont | Mit csinál |
|---|---|
| `F3`, *Fájl > Megtekintés > Ahogy van* | A kurzor alatti fájlt úgy jeleníti meg, ahogy a fajtája a legjobban mutat (lásd lent) |
| `Alt+F3`, *Fájl > Megtekintés > Másik megjelenítő* | A Navigator megjelenítőjében mutatja, sosem táblázatként, archívumként vagy a `viewers.ini` programjával |
| *Fájl > Megtekintés > Szövegként*, *Hexaként* | Szöveges vagy hexa módban nyitja meg a megjelenítőt |
| *Fájl > Megtekintés > Adatbázisként* | Egy dBase- vagy SQLite-fájlt [táblázatként](#táblázatok) nyit meg, a nevétől függetlenül |
| *Fájl > Megtekintés > Táblázatkezelőként* | Egy CSV- vagy TSV-fájlt táblázatként nyit meg |
| *Fájl > Megtekintés > Megnyitás* | Egy [fájlválasztó párbeszédablakban](dialogs.md#fájl-kiválasztása) kiválasztott fájlt jelenít meg, fájlkezelő nélkül |
| `Alt+PgDn` | Egy fájlt jelenít meg a korábban megtekintett fájlok listájából |

Az `F3` a dBase-, SQLite- és CSV-fájlokat táblázatként nyitja meg, egy archívumba pedig belép, ahogy az `Enter` is.
Egyébként, ha a `viewers.ini` megnevez egy programot a fájlhoz, az a program mutatja meg
([fájltársítások](user-menu.md#fájltársítások)); különben a Navigator megjelenítője. Ha a beállítások
[Rendszer](settings.md#rendszer) oldalán a *Belső megjelenítő* nincs bejelölve, az `F3` a `viewers.ini` programját
futtatja, különben a `$PAGER` programot.

Egy könyvtáron az `F3` kiszámítja a benne lévő összes elem méretét.

## Amit különlegesen mutat

Egyes fájlok nem a szövegükként jelennek meg. A `Shift+F3` vagy a *Megtekintés > Jelölőnyelv nézet* vált e nézet és
a fájl saját szövege között; az alsó kereten lévő jelzés, például a `{Markdown}`, áthúzott, amíg a szöveget látja, és
egy kattintás rá szintén vált.

![Egy Markdown-fájl oldalként megjelenítve: aláhúzott címsor, egy bekezdés, egy felsorolás és egy táblázat, az alsó kereten a {Markdown} jelzéssel](shots/markup-view.svg)

- **A Markdown és a HTML** oldalként jelenik meg: a címsorok, listák, táblázatok, idézetek és
  kódblokkok elrendezve, a bekezdések az ablak szélességéhez igazítva. A terminál megnyithatja az oldalon lévő
  hivatkozásokat. Az `F7` keresés magának a fájlnak a szövegében keres, és a találat helyét az oldalon mutatja.
- A *documents* [bővítménnyel](plugins.md) **a reStructuredText, EPUB, Word és OpenDocument fájlok** is oldalként jelennek
  meg, **a PDF** pedig a szövegeként, oldalanként: a benne lévő képek kimaradnak, és az `F7` nem találja meg a PDF
  szövegét, amely tömörítve van a fájlban.
- **Az ANSI-grafika** (`.ans`) a saját színeivel rajzolódik ki, ahogy egy DOS-képernyő vagy egy BBS rajzolta: a
  437-es kódlap blokkjaival és vonalaival, a tizenhat VGA-színnel és a kurzor mozgásaival. A `Shift+F3` helyette a
  vezérlőkódjait mutatja.
- **A kép** képként jelenik meg egy olyan terminálon, amely képes megrajzolni, a kitty grafikus protokollján vagy
  sixelen keresztül. A legtöbb képfajtához a Pillow Python-csomag szükséges (`pip install navigator-fm[images]`);
  nélküle csak a PNG-képek rajzolódnak ki kittyn. Máshol a kép bájtjai jelennek meg. A `--graphics` kapcsoló a
  [parancssorban](command-line.md#színek-és-karakterek) megadja, mire képes a terminál, ha a terminál
  megkérdezése nem sikerül.
- **A JSON, YAML, TOML, XML és a property list fájlok** szövegként nyílnak meg, és a `Shift+F3` [adatfaként](#az-adatfa)
  mutatja őket.
- **A dBase-, SQLite- és CSV-fájlok** rekordok [táblázataként](#táblázatok) nyílnak meg, saját ablakban.

A 4 MB-nál nagyobb fájl, illetve a 64 MB-nál nagyobb kép a szövegeként jelenik meg. A
[Megjelenítés típusai](settings.md#megjelenítés-típusai) beállítások határozzák meg, mely fajták jelennek meg különlegesen,
és mely fájlmaszkok alapján.

## Gyorsnézet

A `Ctrl+Q` a kurzor alatti fájlt a másik panel helyén mutatja, és követi a kurzort, ahogy az mozog. A `Tab`
billentyű a nézetbe viszi a billentyűzetet, ahol a megjelenítő billentyűi működnek.

![Gyorsnézet a jobb oldali panel helyén: a bal oldali panel kurzora alatti LICENSE fájl szövege](shots/quick-view.svg)

## Keresés

Az `F7` a fájlban keres. A `Shift+F7` újra keres, a `Ctrl+F7` visszafelé keres.

![A megjelenítő Keresés párbeszédablaka: a szöveg, ugyanaz a szöveg hexa bájtokként, a beállítások és az irány](shots/viewer-find.svg)

- A *Keresés* a keresendő szöveg. A *Hexa* ugyanez a keresés hexadecimális számjegyekkel írt bájtokként; abba a
  sorba gépeljen, amelyik jobban illik ahhoz, amit keres.
- A *Kis- és nagybetű* megkülönbözteti a nagybetűket a kisbetűktől.
- Az *Egész szavak* átugorja a szöveget ott, ahol az egy hosszabb szó része.
- *Irány*: *Előre* a fájl vége felé, vagy *Vissza* az eleje felé.

Egy nagy fájl keresése mutatja a haladását, és a *Leállítás*, az `Esc` vagy az `Enter` befejezi.

## Ugrás egy címre

Hexa módban az `F5` egy *Cím* megadását kéri, ami egy hexadecimálisan írt pozíció a fájlban, és onnan mutatja a
fájlt.

## Sorok szűrése

A `Ctrl+G` vagy a *Megtekintés > Sorok szűrése* csak azokat a sorokat mutatja, amelyek tartalmaznak egy szöveget.

![A Sorok szűrése párbeszédablak: az error szöveg, valamint a Reguláris kifejezés, a Kis- és nagybetű és a Fordítás beállítás](shots/filter-lines.svg)

- A *Reguláris kifejezés* reguláris kifejezésként értelmezi a szöveget.
- A *Kis- és nagybetű* megkülönbözteti a nagybetűket a kisbetűktől.
- A *Fordítás (nem illeszkedő sorok)* beállítás azokat a sorokat mutatja, amelyek nem tartalmazzák.

## Az adatfa

Egy JSON-, YAML-, TOML-, XML- vagy property list fájlon a `Shift+F3` faként mutatja az adatokat, és a `Shift+F3`
ismét visszavált a szövegre. Az alsó sor a kurzor alatti csomópont útvonala.

![Egy JSON-fájl adatfája: kulcsai és értékei, a panels és a servers ág kinyitva, alul a .panels, a kurzor alatti csomópont útvonala](shots/data-tree.svg)

| Billentyű | Mit csinál |
|---|---|
| `F7` | Keresés a kulcsokban és értékekben; a `Shift+F7` újra keres |
| `Ctrl+S` | Egy kulcs megkeresése gépelés közben |
| `Ctrl+Ins` | A csomópont útvonalának másolása a vágólapra |
| `Ctrl+Shift+C` | A csomópont értékének másolása a vágólapra |
| `Shift+F4` | A fájl szerkesztése |
| `Esc` | Az ablak bezárása |

Az *Adatok* menüben ugyanezek a parancsok vannak, és a *Mindet kibont*.

## Keresés táblázatban

A táblázatban az `F7` egy szöveget keres a rekordokban. A `Shift+F7` megismétli a keresést.

- A *Keresendő szöveg* a keresett szöveg.
- A *Kis- és nagybetű* megkülönbözteti a nagybetűket a kisbetűktől.
- *Hatókör*: *A kurzor mezőjében* csak abban az oszlopban keres, amelyben a kurzor áll, a *Minden mezőben* minden
  oszlopban.
- *Irány*: *Előre* a kurzortól az utolsó rekord felé, *Vissza* az első felé, vagy *Teljes hatókör* az első
  rekordtól kezdve.

## Táblázatok

A dBase-, SQLite- vagy CSV-fájl rekordok táblázataként nyílik meg.

![Egy CSV-fájl táblázatként: öt oszlopos fejlécsor és nyolc rekord, az alsó kereten 1/8](shots/table-view.svg)

- Az `F2` a táblázat szerkezetét mutatja: a mezőit és azok típusát.
- Egy memómezőn az `F3` egy párbeszédablakban mutatja a memó szövegét, ahol a megjelenítő billentyűi működnek.
- Egy SQLite-fájlon az `F6` egy lekérdezést kér. Csak olvasó lekérdezés fut le; a fájl sosem változik meg.
- Egy CSV- vagy TSV-fájlon a `Shift+F6` beállítja, hogyan vágódik cellákra: az *Elválasztó* (*Vessző*,
  *Pontosvessző*, *Tabulátor*, *Függőleges vonal*, vagy *Egyéb* a mellé gépelt karakterrel), hogy az első sor
  fejléc-e (*Az első sor fejléc*), és a *Kódolás* értékét.
