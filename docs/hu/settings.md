# Beállítások

A *Beállítások > Beállítások* tizenöt lapon tartalmazza az összes beállítást. A `Ctrl+PgUp` és a `Ctrl+PgDn`
lapot vált; a *Beállítások > Konfiguráció* és a *Beállítások > Fájlkezelő* menüpontjai a párbeszédablakot a
saját lapjukon nyitják meg. Ha az egeret egy beállításon nyugtatja, megjelenik, mire való.

Az *OK* azonnal alkalmazza a változtatásokat, és a `navigator.ini` fájlba írja őket. A *Mégse* elveti őket.

![A Beállítások párbeszédablak a Megerősítések lapon, felül a lapok füleivel](shots/settings.svg)

## Rendszer

![A Beállítások párbeszédablak a Rendszer lapon: a kapcsolók, az ideiglenes könyvtár, a teendő váratlan hiba esetén, az akadásjelentés és a root-hozzáférés](shots/settings-system.svg)

- *Belső szerkesztő* és *Belső megjelenítő*: az `F4` és az `F3` a Navigator saját szerkesztőjét és
  megjelenítőjét használja. Kikapcsolva a `$EDITOR` és a `$PAGER` által megnevezett programot futtatják.
- *Rendszervágólap*: másolás az asztal vágólapjára és beillesztés onnan. Kikapcsolva a Navigator saját vágólapot
  használ.
- *Rejtett fájlok mutatása*: egy új panel megjeleníti a rejtett fájlokat. A `Ctrl+H` egy panelen kapcsolja át.
- *Szinkron másolás után*: minden másolt fájl a lemezre íródik, mielőtt késznek számít.
- *Belső terminál*: a `Ctrl+O` a Navigatoron belül mutatja a konzolt. Kikapcsolva az egész terminált átadja a
  parancsértelmezőnek.
- *Parancsablakok nagyítva* és *Parancsablakok modálisan*: hogyan nyílik meg a saját ablakban futtatott parancs.
- *Ideiglenes könyvtár*: ide kerülnek az ideiglenes fájlok. Üresen a `$TMPDIR` az.
- *Váratlan hibák*: egy váratlan hiba vagy üzenetet jelenít meg a részleteivel, vagy kilép a Navigatorból, és
  kiírja azokat.
- *Akadásjelentés ennyi után*: hány másodpercig nem válaszolhat a Navigator, mielőtt az okát az `errors.log`
  fájlba írja.
- *Root-hozzáférés*: hogyan lehet rootként újra elvégezni egy lépést, amelyet a jogosultságok miatt elutasítottak:
  `sudo` vagy `pkexec` segítségével, vagy sehogy.
- *Root nyitva marad tétlenül*: hány percig marad nyitva a root-hozzáférés az utolsó használat után. Lásd:
  [Munka rootként](as-root.md).

## Indulás

![A Beállítások párbeszédablak az Indulás lapon: az indulási és kilépési beállítások](shots/settings-startup.svg)

- *Felhasználói menü automatikus indítása*: a felhasználói menü (`F2`) megnyílik a Navigator indulásakor.
- *Előzmények törlése*: a nem rögzített előzménybejegyzések minden induláskor törlődnek.
- *Kilépés egy óra tétlenség után*: a Navigator kilép, ha egy óráig nem nyomnak meg billentyűt és nem
  kattintanak.
- *Asztal automatikus mentése*: kilépéskor az ablakok mentődnek, és a következő induláskor visszaállnak.
- *Könyvtár megőrzése*: az aktív panel megtartja a könyvtárát egy parancs után és a visszaállított asztalon.

## Felület

![A Beállítások párbeszédablak a Felület lapon: a képernyő beállításai, az előzmények mérete és a tippek késése, valamint a nyelv, a színek, a glifák, a jelölők, az irány, a lapok és az ablaklista](shots/settings-interface.svg)

- *Óra*, *Menüsor elrejtése*, *Billentyűsor elrejtése*: az óra a menüsoron, maga a menüsor (az `F10`
  megnyomásáig) és a billentyűsor a legalsó sorban.
- *ESC a felhasználói képernyőre*: az `Esc` üres parancssorban a következő billentyűig megmutatja a konzolt.
- *Parancssor elrejtése* és *Parancssor automatikus elrejtése*: a parancssor elrejtése mindig, illetve amíg üres.
- *Blokk kurzor beszúráskor*: blokk alakú kurzor a parancssorban.
- *Szerkesztő helyzete* és *Megjelenítő helyzete*: a fájl abban az ablakban és azon a helyen nyílik meg újra,
  ahol otthagyták.
- *Szerkesztési előzmények*, *Megtekintési előzmények*, *Könyvtárelőzmények*: megőrzik azokat a listákat,
  amelyeket az `Alt+PgUp`, az `Alt+PgDn` és az `Alt+Backspace` mutat.
- *Előzmények*: hány bejegyzést őriz meg az egyes előzménylisták.
- *Tipp késése (ms)*: mennyi ideig kell az egérnek nyugodnia, mielőtt megjelenik egy tipp; 0 esetén soha.
- *Nyelv*: a feliratok és üzenetek nyelve.
- *Színek*: hány színt küldjön a terminálnak.
- *Glifák*: milyen karaktereket feltételez a terminál betűtípusáról: egyszerű ASCII-t, Unicode-ot vagy egy Nerd
  Font ikonjait.
- *Halvány az ablak mögött*: ami egy párbeszédablak mögött van, halványan rajzolódik ki.
- *Jelölők*: hogyan rajzolódnak ki a jelölőnégyzetek és a választógombok.
- *Szöveg iránya*: balról jobbra, jobbról balra vagy a nyelv írásiránya szerint.
- *Lapok*: hol mutatja ez a párbeszédablak a füleit.
- *Ablaklista*: megjelennek-e a nyitott ablakok a menüsoron, számukkal vagy a címükkel.

## Megerősítések

Minden jelölőnégyzet azt kéri, hogy a Navigator kérdezzen rá a művelet előtt: egy fájl törlése, több fájl
törlése, egy nem üres könyvtár törlése, írásvédett fájlok törlése, egy másolás által megnevezett könyvtár
létrehozása, egy fogd és vidd művelet, a kilépés, a mentés a szerkesztőben, egy könyvjelző törlése és egy olyan
parancsablak bezárása, amelynek a parancsa még fut.

## Védők

![A Beállítások párbeszédablak a Védők lapon: a kiválasztott és az elérhető képernyővédők, valamint az indulásukig eltelő idő](shots/settings-savers.svg)

A képernyővédő átveszi a képernyőt, ha egy ideig nem nyomnak meg billentyűt és nem kattintanak.

- A *Kijelöltek* listán lévő képernyővédők felváltva futnak. A *Hozzáad* gomb egyet átvesz az *Elérhetők*
  listáról, az *Eltávolít* gomb pedig kiveszi.
- Az *Idő* a várakozás hossza, vagy *Soha*.
- *Hívás egérrel*: ha az egérmutatót a jobb felső sarokba viszi, azonnal elindul egy képernyővédő; amíg a jobb
  alsó sarokban van, egy sem indul.

## Ország

![A Beállítások párbeszédablak az Ország lapon: a dátumformátum, az idő, a hét első napja, a naptár és egy példa](shots/settings-country.svg)

- *Dátumformátum*: a dátumok írásának sorrendje, vagy *Egyéni*, ekkor a formátum az *Egyéni formátum* sorban
  van kiírva.
- *Idő*: 12 vagy 24 órás óra.
- *A hét kezdete*: a hét első napja a naptárakban.
- *Naptárrendszer* és *Naptárnézet*: melyik naptárat mutatja a Naptár ablak, és a Gergely-naptár mellett áll-e.

A *Példa* egy dátumot és időt mutat a választott módon írva.

## Szerkesztő/megjelenítő

![A Beállítások párbeszédablak a Szerkesztő/megj. lapon: a szerkesztő és a megjelenítő beállításai, a margók, a tabulátorméret, a sorvég és a tartalék kódolás](shots/settings-editor-viewer.svg)

Ezekkel indul egy új szerkesztő- vagy megjelenítőablak. A szerkesztő beállításainak többsége egy-egy ablakra az
ablak *Beállítások* menüjéből is átkapcsolható.

A szerkesztő beállításai:

- *Biztonsági másolatok*: az `F2`-vel történő mentés a régi fájlt `NAME.bak` néven megtartja.
- *A Backspace csökkenti a behúzást*: a `Backspace` a sor eleji üres helyen egy feljebb lévő sor behúzására lép
  vissza.
- *Automatikus zárójelek*: a `(`, `{` vagy `[` beírása a párját is beírja.
- *Automatikus behúzás*: az `Enter` az új sort a fölötte lévőhöz hasonlóan húzza be.
- *Automatikus tördelés* és *Sorkizárás tördeléskor*: a jobb margón túl gépelt sor tördelődik, a visszamaradó
  sor pedig a margóig szélesedik.
- *Függőleges blokkok*: a blokkok oszlopként jelölődnek ki.
- *Optimális kitöltés*: a tabulátorpozícióig érő szóközök tabulátorként íródnak ki.
- *Sor kiemelése* és *Oszlop kiemelése*: a kurzor sora és oszlopa kiemelve látszik.
- *Tartós blokkok*: a blokk kijelölve marad, amikor a kurzor elmozdul. *Blokkok felülírása*, ha az előbbi ki van
  kapcsolva: a gépelés és a beillesztés lecseréli a blokkot.
- *Fájl zárolása*: a szerkesztő zárolja a fájlját, és ezt a zárolást más programok is látják.
- *A Tab tabulátort szúr be*: a `Tab` tabulátor karaktert szúr be, nem szóközöket.
- *Sorszámok*: a sorok bal oldalon számozva vannak.
- *Nyelvi kiszolgáló*: egy új szerkesztő megnyitja a szövegét azon a [nyelvi kiszolgálón](editor.md#nyelvi-kiszolgálók),
  amelyet az `lsp.ini` megnevez hozzá. Alapértelmezés szerint ki van kapcsolva, mivel egy programot indít.
- *Beállítássáv*: az alsó keret mutatja az ablak beállításait, és egy kattintás átkapcsol egyet.

A megjelenítő beállításai: a *Hexa mód* hexadecimálisan nyitja meg a fájlokat, a *Sorok tördelése* tördeli a
hosszú sorokat, a *Beállítássáv* pedig ugyanaz, mint a szerkesztőé.

- *Bal margó*, *Jobb margó*, *Bekezdés*: a [bekezdések formázásának](editor.md#margók) margói.
- *Tabulátorméret*: egy tabulátor szélessége.
- *Sorvég (szerkesztő)*: az új fájl sorvége.
- *Tartalék kódolás*: aminek a szerkesztő a fájlt olvassa, ha az nem UTF-8.

## Megjelenítés típusai

![A Beállítások párbeszédablak a Megjelenítés típusai lapon: minden fájlfajta, amelyet az F3 különlegesen mutat, egy kapcsolóval és a fájlmaszkjaival](shots/settings-viewer-types.svg)

Mely fájlokat mutatja az `F3` másként, mint szövegként: a Markdownt, a reStructuredTextet és a HTML-t oldalként,
a PDF-et a szövegeként, a képeket képként, a CSV-t és a TSV-t táblázatként, a strukturált fájlokat (JSON, YAML,
TOML, XML) pedig faként. Mindegyikhez tartozik egy bekapcsoló jelölőnégyzet és egy sor
[fájlmaszk](panels.md#fájlmaszkok), amely megmondja, mely fájlokra vonatkozik. Az *SQLite adatbázisok* azoknak a
fájloknak a maszkja, amelyeket adatbázisként kell megnyitni.

## Fájlpanelek

![A Beállítások párbeszédablak a Fájlpanelek lapon: a panelek viselkedése és megjelenítési beállításai, a jobb gomb és a könyvtárbeállítások megjegyzése](shots/settings-file-manager.svg)

Viselkedés:

- *Automatikus könyvtárváltás*: a panel követi a kurzort a mellette lévő fában.
- *Húzás az oszlopokból*: a fájlok egérrel kihúzhatók a panelből.
- *Sípszó másolás után*: a terminál csengője megszólal, amikor egy másolás véget ér.
- *ENTER megnyitja az archívumot*: az `Enter` egy archívumon könyvtárként belép abba.
- *ENTER csatolja a lemezképeket*: az `Enter` egy `.iso` vagy `.img` fájlon csatolja és megnyitja azt.
- *A SPACE váltja a kijelölést*, *A DEL fájlokat töröl*, *BS - a szülőkönyvtárba*: ezek a billentyűk a panelen
  működnek, amíg a parancssor üres.
- *←/→ billentyűk*: a nyilak, a `Home` és az `End` a szöveget tartalmazó parancssort szerkesztik. Kikapcsolva ezt
  a `Shift` billentyűvel együtt teszik.
- *Panelek automatikus frissítése*: a panel újraolvassa a könyvtárát, ha az a lemezen megváltozik.
- *Az F8 a kukába helyez*: az `F8` törlés helyett a Kukába helyezi a fájlokat.
- *Más fájlok az asztalnak*: az `Enter` olyan fájlon, amelyhez nincs program beállítva, az asztal alkalmazásában
  nyitja meg.
- *Kurzor vissza utolsó helyére*: egy könyvtárba visszatérve a kurzor oda kerül, ahol otthagyták.
- *Miller-oszlop szélessége*: egy oszlop szélessége a Miller-nézetben.

Megjelenítés:

- *Oszlopcímek*: fejlécsor az oszlopok fölött.
- *Infó elválasztó*: vonal a lista alatti összesítők fölött.
- *Jelölőkarakter* és *Jel*: a jelölt fájlt egy jel mutatja, és hogy melyik.
- *Hivatkozás célsora*: a panel alatti sor megmutatja, hová mutat egy szimbolikus hivatkozás.
- *Beállításjelzők*: az alsó keret mutatja a panel beállításait, és egy kattintás átkapcsol egyet.
- *Git állapot*: git munkafában minden fájl állapota, a címben pedig az ág.

A *Jobb gomb* megadja, mit csinál a jobb egérgomb a panelen: megnyitja a helyi menüt, vagy fájlokat jelöl.
A *Könyvtárbeállítások megjegyzése* megadja, mely könyvtárak őrzik meg saját rendezési sorrendjüket,
nézetüket, oszlopaikat és fájlmaszkjukat.

## Infópanel

![A Beállítások párbeszédablak az Infópanel lapon: az információs panel sorai, mind bejelölve](shots/settings-drive-info.svg)

Mely sorokat mutatja az információs panel (`Ctrl+L`): a könyvtár nevét, összesítőit, a kurzor alatti fájlt, a
médiaadatokat, a kötet méretét, szabad helyét és címkéjét, a gép memóriáját és a könyvtár információs fájlját.

## Panel alapértékek

![A Beállítások párbeszédablak a Panel alapértékek lapon: a rendezési sorrend, a lista alatti sorok, a bal panel és a panel módja](shots/settings-panel-defaults.svg)

Hogyan indulnak egy új fájlkezelő panelei.

- *Sorrend* és *Fordított sorrend*: a fájlok listázásának sorrendje.
- *Könyvtár hossza*: minden könyvtár mérete kiszámítódik és megjelenik.
- *Aktuális fájl*, *Kijelölt fájlok*, *Összesítők*, *Szabad hely*: a lista alatti sorok.
- *Fájlok kiemelése*: a fájlok típusuk szerint színeződnek.
- *Futtathatók először* és *Archívumok először*: ezek a fájlok a többi előtt szerepelnek a listában.
- *Az új kezelő bal panele ez lesz*: fájlpanel, információs panel, fa, vagy semmi.
- *Panel módja*: az egyszerű, a részletes vagy a listanézet.

## Oszlopok

![A Beállítások párbeszédablak az Oszlopok lapon: az oszlopok a lemezhez, a fájlkereséshez és az archívumhoz](shots/settings-column-defaults.svg)

Mely oszlopokat mutatja a panel a részletes nézetében, háromféle listához külön beállítva. Az `Alt+K` egy
panelen változtatja meg őket; lásd: [Oszlopok beállítása](panels.md#oszlopok-beállítása).

- *Meghajtó*: könyvtár a lemezen vagy egy kiszolgálón. Az oszlopok: *Méret*, *Attribútumok*, *Hivatkozások*
  (hány neve van a fájlnak), *Tulajdonos* és *Dátum*.
- *Keresés*: az a lista, amellyel a [Fájl keresése](panels.md#fájl-keresése) megtölt egy panelt. Ugyanezek az oszlopok.
- *Archívumok*: egy archívum belseje. *Eredeti méret*, *Tömörített méret*, *Arány* (mennyire tömörödött),
  *Attribútumok*, *Tulajdonos* és *Dátum*.

## Kiemelés

![A Beállítások párbeszédablak a Kiemelés lapon: a panelek által színezett öt csoport fájlmaszkjai](shots/settings-highlight-groups.svg)

Annak az öt csoportnak a [fájlmaszkjai](panels.md#fájlmaszkok), amelyeket a panelek színeznek: *Képek*, *Hang és
videó*, *Dokumentumok*, *Forráskód* és *Ideiglenes fájlok*. Az a fájl, amely illeszkedik egy csoport maszkjára,
a csoport színével jelenik meg a listában, amíg a panelen be van jelölve a *Fájlok kiemelése*. Maguk a színek a
téma színei, és a *Beállítások > Színek* alatt módosíthatók ([Színek](customizing.md#színek)).

Ezek a csoportok a panelekben lévő neveket színezik; hogy a megjelenítőben és a szerkesztőben a fájlon belüli
szöveg milyen színeket kap, azt a `highlight.ini` határozza meg ([Szintaxiskiemelés](editor.md#szintaxiskiemelés)).

## Kommunikáció

![A Beállítások párbeszédablak a Kommunikáció lapon: a kapcsolatok időzítései, a letöltött fájlok, az asztal-integráció, az ssh-beállítások és az értesítések](shots/settings-remote.svg)

- *Keep-alive*: milyen gyakran küld a Navigator üzenetet, hogy nyitva tartsa a kiszolgálóval fennálló kapcsolatot.
- *Csatlakozás várakozása*: mennyi ideig kell várni a kiszolgáló válaszára.
- *Tétlen kapcsolat bezárása*: mennyi ideig marad nyitva egy nem használt kapcsolat.
- *Változások keresése*: milyen gyakran ellenőrzi a Navigator, hogy egy kiszolgáló könyvtára megváltozott-e.
- *A módosított letöltött fájl visszamegy*: feltöltődjön-e újra a letöltött fájl, amelyet egy program
  megváltoztatott: rákérdezés után, mindig vagy soha.
- *Asztal-integráció*: melyik asztali környezet szolgáltatásai szolgálnak a kötetekhez, a kapcsolatokhoz és a
  fájlok megnyitásához.
- *A távoli héj ssh-beállításai*: szavak, amelyek minden távoli héj `ssh` parancsához hozzáadódnak.
- *Értesítés, ha egy hosszú művelet felügyelet nélkül ér véget*: hogyan kap értesítést az asztal arról, hogy egy
  hosszú művelet véget ért, miközben a terminál a háttérben volt.

## Eszközök

![A Beállítások párbeszédablak az Eszközök lapon: az age azonosítófájljai, valamint hogy a folyamatlista, a szolgáltatások és a rendszerfigyelő milyen gyakran olvas](shots/settings-tools.svg)

- *Age azonosítófájlok*: azok a kulcsfájlok, amelyekkel az `age` visszafejt.
- *Folyamatlista frissítése*, *Szolgáltatások frissítése*, *Rendszerfigyelő frissítése*: milyen gyakran
  frissülnek ezek az ablakok.
- *Szolgáltatáskezelő*: melyik szolgáltatáskezelővel kommunikál a Szolgáltatások ablak.
- *F3 által mutatott naplósorok*: egy szolgáltatás naplójából mennyit nyit meg az `F3`.
