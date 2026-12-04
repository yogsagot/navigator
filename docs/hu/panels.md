# Panelek

A fájlkezelő két panelt mutat egymás mellett, mindegyik egy-egy könyvtár fájljait sorolja fel. Egyikük az aktív:
azon van a kurzorsáv, a parancsok az ő fájljain dolgoznak, és az eredmény helyeként általában a másik panel
könyvtárát ajánlják fel.

![Egy panel: elöl a könyvtárak, utánuk a fájlok a méretükkel, alul három sor a kurzor alatti fájlról](shots/panel.svg)

## Mozgás

| Billentyű | Mit tesz |
|---|---|
| `Tab` | Váltás a másik panelre |
| `Up`, `Down`, `PgUp`, `PgDn`, `Home`, `End` | A kurzor mozgatása |
| `Enter` | Belépés egy könyvtárba vagy archívumba, program futtatása vagy fájl megnyitása |
| `Backspace`, `Ctrl+PgUp` | Ugrás a szülőkönyvtárba |
| `Ctrl+\` | Ugrás a gyökérkönyvtárba |
| `Ctrl+R` | A könyvtár újraolvasása |
| `Alt+Backspace` | A korábban meglátogatott könyvtárak listája |
| `Alt+=` | Ugyanannak a könyvtárnak a megjelenítése a másik panelen |
| `Ctrl+U` | A két panel felcserélése |

A begépelt betűk a panelek alatti parancssorba kerülnek; lásd [a parancssort](console.md).

A panel magától újraolvassa a könyvtárát, ha abban valami megváltozik.

## Nézetek

A `Ctrl+Y` a panel három nézete között vált:

![Egy panel részletes nézetben: minden fájl neve, mérete, attribútumai és dátuma oszlopokban](shots/panel-detailed.svg)

- *Egyszerű*: nevek és méretek.
- *Részletes*: a nevek mellett oszlopokban a méret, az attribútumok, a tulajdonos és a dátum. Az `Alt+K`
  választja ki az oszlopokat.
- *Lista*: csak a nevek, több oszlopban.

Az egyszerű és a részletes nézetben a `Left` és a `Right` görgeti a hosszú neveket. A részletes nézetben egy
kattintás az oszlop címére aszerint rendez, egy második kattintás pedig megfordítja a sorrendet.

A `Ctrl+H` megjeleníti vagy elrejti a rejtett fájlokat, az `Alt+I` pedig megjeleníti vagy elrejti a lista alatti
sorokat.

## Rendezés

Az `Alt+B` választja ki a panel sorrendjét: név, kiterjesztés, méret, idő, attribútumok, tulajdonos vagy típus
szerint, mindegyiket bármelyik irányban, vagy rendezetlenül. A könyvtárak a fájlok előtt szerepelnek.

## Fájlok jelölése

A parancsok a jelölt fájlokon dolgoznak, vagy a kurzor alatti fájlon, ha nincs jelölt.

| Billentyű | Mit tesz |
|---|---|
| `Ins`, vagy `Space` üres parancssorral | A fájl jelölése vagy a jelölés megszüntetése, és lépés lefelé |
| `Gray +` | Egy maszkra illeszkedő fájlok jelölése |
| `Gray -` | Egy maszkra illeszkedő fájlok jelölésének megszüntetése |
| `Gray *` | A jelölések megfordítása |
| `Ctrl+A` | Minden jelölése |

Egérrel a középső gomb jelöl meg egy fájlt, és vele húzva minden érintett fájl jelölt lesz. A `Shift` vagy a
`Ctrl` bal kattintással a kurzortól a kattintott fájlig jelöl.

A lista alatti sorok megmondják, hány fájl jelölt, és mekkora az összméretük.

## Gyorskeresés

A `Ctrl+S` név szerinti keresést indít: gépelje be az első betűket, és a kurzor az első olyan névre ugrik, amely
ezekkel kezdődik. A `Ctrl+S` ismét a következőre ugrik. Az `Esc` befejezi a keresést; bármely más billentyű
befejezi, és azt teszi, amit egyébként, így az `Enter` egyenesen belép a megtalált könyvtárba.

## Másolás a vágólapon át

A `Ctrl+C` a kijelölést másolja, a `Ctrl+X` kivágja; a `Ctrl+V` egy másik könyvtárban beilleszti oda a fájlokat,
úgy kérdezve, ahogy a [Másolás és áthelyezés](file-operations.md#másolás-és-áthelyezés) teszi. Az `Esc` elfelejti a
fájlokat. Ezek a billentyűk akkor működnek a panelen, ha a parancssor üres.

## A másik oldal

A nem aktív oldal a panel helyén mást is mutathat:

| Billentyű | Mit mutat |
|---|---|
| `Ctrl+T` | Könyvtárfát |
| `Ctrl+Q` | A kurzor alatti fájl gyorsnézetét |
| `Ctrl+L` | [Információkat](#az-információs-panel) a könyvtárról, a lemezről és a kurzor alatti fájlról |

Ugyanaz a billentyű visszahozza a panelt. A `Ctrl+F1` és a `Ctrl+F2` elrejti a bal, illetve a jobb oldalt, a
`Ctrl+P` a nem aktív oldalt rejti el, az `Alt+Left` és az `Alt+Right` pedig az oldalak közötti elválasztót
mozgatja.

Az `Alt+F12` Miller-oszlopokra vált: keskeny oszlopok sorára, az útvonal minden könyvtárához egy-egy oszloppal, és
a kurzor alatti elem előnézetével.

![Miller-oszlopok: az src könyvtár, benne a navkit könyvtár a kurzor alatti widget.py-jal, és a widget.py szövegének eleje](shots/miller.svg)

## Az információs panel

A `Ctrl+L` a másik panel helyére az aktív panelről szóló információkat tesz, a `Ctrl+L` ismét pedig visszahozza a
panelt. Mozgás közben követi az aktív panelt:

![Az információs panel: a könyvtár és összesítései, a kurzor alatti fájl a típusával, méretével, időpontjaival, attribútumaival, tulajdonosával és hivatkozásaival, a lemez mérete, szabad helye és címkéje, valamint a memória](shots/info-panel.svg)

- a könyvtár neve, és hogy hány fájlt tartalmaz és mekkora méretben;
- a kurzor alatti fájl: típusa, mérete, időpontjai, attribútumai, tulajdonosa, hivatkozásainak száma és inode-ja.
  Egy kép, hang, videó, PDF és program ennél többet kap: a méretét képpontban, a hosszát, a sávjait, az oldalait,
  illetve a programhoz szükséges könyvtárakat. Hangnál és videónál ehhez az FFmpeg `ffprobe` programja kell;
- a fájlrendszer, amelyen a könyvtár van: mérete, szabad helye, valamint eszköze vagy címkéje. Kiszolgálón a
  kiszolgáló és a kapcsolat módja; archívumban az archívum;
- a számítógép memóriája, amennyit a programok még használhatnak, és amennyit maga a Navigator foglal;
- a könyvtár információs fájlja, a `DirInfo` vagy a `File_ID.DIZ`, ha van ilyen.

Ha több van annál, ami elfér, a `Tab` a billentyűzetet ide viszi, hogy a nyilakkal, a `PgUp` és a `PgDn`
billentyűvel görgethesse; az egér görgője is görgeti. A beállítások [Infópanel](settings.md#infópanel) oldala
választja ki, mely sorok látszanak.

## Több fájlkezelő

A `Ctrl+F3` újabb fájlkezelő ablakot nyit. Az ablakok közötti mozgásról az [Ablakok](windows.md) oldal szól.

## Fájlmaszkok

Több párbeszédablak fájlmaszkot fogad el. A maszk egy vagy több, `;`-vel elválasztott minta, amelyben a `*`
bármilyen szöveget, a `?` pedig egyetlen tetszőleges karaktert jelent. A `-` jellel kezdődő minta kizárja, amire
illeszkedik, és az utolsó, egy névre illeszkedő minta dönt: a `*;-*.bak` minden fájl a biztonsági másolatok
kivételével.

## Panelbeállítások

Az `Alt+S` vagy a *Panel > Panel beállítása* azt állítja be, hogyan sorolja fel az aktív panel a fájljait.
Ugyanezek a választások minden új panelre a [beállítások](settings.md#panel-alapértékek) *Panel alapértékek*
oldalán találhatók.

- A *Sorrend* választja ki a sorrendet: név, kiterjesztés, méret, idő, attribútumok, tulajdonos vagy típus szerint,
  vagy rendezetlenül. A *Fordított sorrend* megfordítja.
- A *Könyvtár hossza* minden könyvtár méretét kiszámítja és megjeleníti.
- Az *Aktuális fájl*, a *Kijelölt fájlok*, az *Összesítők* és a *Szabad hely* választja ki a lista alatt
  megjelenő sorokat.
- A *Fájlok kiemelése* a fájlokat típusuk szerint színezi.
- A *Futtathatók először* és az *Archívumok először* ezeket a fájlokat a többi elé sorolja.
- A *Fájlmaszk* a panelt a [maszkra](#fájlmaszkok) illeszkedő fájlokra korlátozza.

## Szűrő

Az `Alt+Del` vagy a *Panel > Kijelölés > Részletes szűrő* azt választja ki, mely fájlokat mutassa a panel a
kiterjesztésük alapján. A párbeszédablak a `*`-ot és a könyvtárban talált minden kiterjesztéshez egy-egy maszkot
sorol fel.

![A Szűrő párbeszédablak: a könyvtár minden kiterjesztéséhez egy maszk, kettő megjelölve](shots/filter.svg)

- A `Space` vagy az `Ins` megjelöl egy maszkot, és a következőre lép. A `+` mindet megjelöli, a `-` egyiket sem, a
  `*` megfordítja a jelöléseket.
- A *Mutatás* a panelen a megjelölt maszkokat mutatja, vagy a kurzor alattit, ha nincs megjelölt.
- Az *Elrejtés* ezeket kihagyja a panelről.
- A *Bezárás* bezárja a párbeszédablakot. A *Mutatás* és az *Elrejtés* után nyitva marad, így folytathatja a
  választást.

A `*` kiválasztása ismét mindent megmutat.

## Fájl keresése

Az `Alt+F7` vagy a *Fájl > Keresés* név és tartalom szerint keres fájlokat.

![A Fájl keresése párbeszédablak: egy fájlmaszk, a keresett szöveg, a beállítások és a hatókör](shots/find-file.svg)

- A *Maszk* azt adja meg, milyen neveket keressen. Egy `*` és pont nélküli egyszerű szó minden vele kezdődő nevet
  megtalál.
- A *Szöveg* a keresést azokra a fájlokra korlátozza, amelyek tartalmazzák a szöveget. Ha üresen hagyja, csak név
  szerint keres.

### Beállítások

- A *Részletes keresés* a *Részletes* gombbal beállított korlátozásokat is alkalmazza.
- A *Kis- és nagybetű* megkülönbözteti a nagybetűket a kisbetűktől a szövegben.
- A *Rekurzív keresés* az alkönyvtárakban is keres.
- Az *Egész szavak* kihagyja azt a szöveget, amely egy hosszabb szó része.
- A *Reguláris kifejezés* a szöveget reguláris kifejezésként értelmezi, amely sorokon átívelően illeszkedik.

### Hatókör

- *A teljes lemez* a panel teljes lemezén keres.
- Az *Aktuális könyvtár* a panel könyvtárában keres.
- A *Minden meghajtó* minden lemezen keres.

### Az eredmények

A megtalált fájlok a panelen jelennek meg, *Keresés:* és a maszk címmel. Ott ugyanúgy megtekintheti, szerkesztheti,
másolhatja és törölheti őket, mint bármely más fájlt; a panel alatti sor megmondja, melyik könyvtárban van az egyes
fájl. Az `Enter` a `..` elemen visszavisz abba a könyvtárba, ahonnan keresett.

### Részletes keresés

A *Részletes* gomb olyan korlátozásokat állít be, amelyek akkor érvényesek, ha a *Részletes keresés* be van
jelölve:

- A *Dátum után* és a *Dátum előtt* a fájlokat aszerint korlátozza, mikor módosultak. A dátum alakja
  év-hónap-nap, például `2026-01-31`.
- A *Méret felett* és a *Méret alatt* méret szerint korlátozza őket.
- A *Fajta* a futtatható fájlokra, a szimbolikus hivatkozásokra, a rejtett fájlokra, a csak olvasható fájlokra
  vagy a törött hivatkozásokra korlátozza őket.

A *Törlés* minden korlátozást eltávolít.

### Csere a fájlokban

Az `Alt+Shift+F7` ugyanezt a párbeszédablakot nyitja meg egy további sorral, a *Csere erre* sorral. Ugyanígy
megkeresi a fájlokat, és mindegyikben lecseréli a szöveget.

## Listafájl készítése

Az `Alt+L` vagy a *Panel > Listafájl készítése* a jelölt fájlok nevét egy szövegfájlba írja.

![A Listafájl készítése párbeszédablak: a lista neve, egy művelet minden fájlhoz és két beállítás](shots/make-list.svg)

- A *Név* a kiírandó fájl. Ha már létezik, a program megkérdezi, hogy lecserélje-e, vagy a végéhez fűzzön.
- A *Művelet*, ha ki van töltve, a listát parancsfájllá alakítja: fájlonként egy sor, amelyben a fájl neve a
  megadott szövegbe kerül. A fájlonkénti több sort `;` választja el.
- Az *Elérési utak a fájlba* minden fájl teljes útvonalát írja ki, nem csak a nevét.
- Az *Utak automatikus megadása* csak annál a fájlnál ír útvonalat, amely nem a listafájl saját könyvtárában van.

Egy műveletben ezek az egyes fájlok nevének részeit jelentik:

| Ezt írja | Ez lesz belőle |
|---|---|
| `!` | A név a kiterjesztése nélkül |
| `.!` | A kiterjesztés a pontjával |
| `!\` | A fájl könyvtára, `/` jellel a végén |
| `!/` | A fájl könyvtára, a záró `/` nélkül |
| `!!` | Egy `!` |

Ha a műveletben egyik sincs ezek közül, a végére kerül a fájl neve: a `cp`-ből `cp name` lesz.

## Csoport kijelölése

A `Gray +` a panel [fájlmaszkra](#fájlmaszkok) illeszkedő fájljait jelöli meg, a `Gray -` pedig megszünteti a
jelölésüket. A *Panel* menüben is megtalálhatók *Csoport kijelölése* és *Csoport kijelölésének megszüntetése*
néven.

![A Kijelölés párbeszédablak egy fájlmaszkkal és a Kivéve a maszk beállítással](shots/select-group.svg)

A *Kivéve a maszk* megfordítja a maszkot: azok a fájlok kapnak jelölést, illetve veszítik el, amelyekre nem
illeszkedik.

## Oszlopok beállítása

Az `Alt+K` vagy a *Panel > Oszlopok beállítása* azt választja ki, mit mutasson a részletes nézet az egyes nevek
mellett: *Méret*, *Attribútumok*, *Hivatkozások*, *Tulajdonos* és *Dátum*.

![Az Oszlopok beállítása párbeszédablak, bejelölt Méret és Dátum oszloppal](shots/columns-setup.svg)

- Az *OK* a bejelölt oszlopokat mutatja.
- A *Rövid* csak a neveket mutatja.
- A *Teljes* minden oszlopot mutat a *Hivatkozások* kivételével.

Az új panel kezdő oszlopai a beállítások [Oszlopok](settings.md#oszlopok) oldalán találhatók.

## Ismétlődések keresése

A *Panel > Ismétlődések keresése* a panel könyvtára alatt azonos tartalmú fájlokat keres, és a panelen sorolja fel
őket, ahogy egy keresés.

![Az Ismétlődések keresése párbeszédablak: fájlmaszk képekhez, legkisebb méret, és bejelölt Keresés alkönyvtárakban](shots/find-duplicates.svg)

- A *Maszk* választja ki, mely fájlokat hasonlítsa össze.
- A *Legkisebb méret* kihagyja a kisebb fájlokat.
- A *Keresés alkönyvtárakban* az alatta lévő könyvtárakban is keres.

Elöl azok a csoportok állnak, amelyek a legtöbb helyet pazarolják, és egy csoport fájljai együtt maradnak,
bármi szerint rendezi is a panelt. Semmi sem lesz jelölt: jelölje meg a nem kívánt másolatokat, és törölje őket az
`F8` billentyűvel. A szimbolikus hivatkozásokat kihagyja, és egy fájl két merev hivatkozású neve nem számít
ismétlődésnek.

## Parancs a panelbe

Az `Alt+Y` vagy a *Panel > Parancs a panelbe* a panel könyvtárában futtat egy héjparancsot, és az általa kiírt
fájlokat (soronként egy fájlnevet) a panel listájaként mutatja. Azokhoz a parancsokhoz való, amelyek arra
felelnek: „mely fájlok?”:

![A Parancs a panelbe párbeszédablak a begépelt git ls-files --modified paranccsal](shots/panelize.svg)

```sh
git ls-files -m
grep -l TODO *.py
```

A `|` jellel kezdődő parancssor ugyanezt teszi a párbeszédablak nélkül.

## Könyvtárelőzmények

Az `Alt+BkSp` vagy a *Panel > Könyvtárelőzmények* felsorolja a könyvtárakat, amelyekben a panelek jártak, a
legutóbbival kezdve. Az *Ugrás* a kurzor alattit nyitja meg az aktív panelen, a *Törlés* pedig eltávolítja a
listából.

![A Könyvtárelőzmények párbeszédablak: hét könyvtár, elöl a legutóbb meglátogatott, és az Ugrás, Törlés és Mégse gomb](shots/directory-history.svg)

## Könyvtár megjegyzése

A *Panel > Megjegyzés ehhez a könyvtárhoz* megőrzi a panel jelenlegi rendezését, nézetét és fájlmaszkját, és
ezeket használja, valahányszor egy panel abban a könyvtárban van. Ha *Az alkönyvtáraira is* be van jelölve,
minden alatta lévő könyvtár ugyanígy jelenik meg, hacsak valamelyiket nem jegyezték meg külön.

A *Megjegyzett könyvtárak* a megjegyzett könyvtárakat mutatja. Az `Enter` odaugrik az egyikhez, a `Del` pedig
elfelejti.
