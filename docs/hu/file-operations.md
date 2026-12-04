# Fájlműveletek

A másolás, az áthelyezés, a hivatkozások készítése, a darabolás és a kódolás a kijelölésen dolgozik: az aktív panel
jelölt fájljain, vagy ha nincs jelölt fájl, a kurzor alatti fájlon. A legtöbbjük a másik panel könyvtárát ajánlja fel
az eredmény helyéül.

## Másolás és áthelyezés

Az `F5` másolja a kijelölést, az `F6` átnevezi vagy áthelyezi. Mindkettő ugyanazt a párbeszédablakot nyitja meg: egy
sort, amely megmondja, hová, a másolási módokat és négy beállítást.

![A Másolás párbeszédablak: hová másoljon, mi legyen a már ott lévő fájlokkal, és négy beállítás](shots/copy.svg)

### Hová

Az, amit a sorba ír, dönti el, mi történik:

| Amit beír | Amit jelent |
|---|---|
| Egy létező könyvtár, vagy `/` végű név | A fájlok abba a könyvtárba kerülnek |
| `*` vagy `?` karaktert tartalmazó név | Minden fájl e maszk szerint kap új nevet ott, ahová kerül |
| Bármely más név, egy kijelölt fájllal | A fájl új neve |
| Bármely más név, több kijelölt fájllal | Létrehozandó könyvtár, amelybe a másolás történik |

A maszk külön vonatkozik a névre és a kiterjesztésre: a `*.bak` minden fájlnak `bak` kiterjesztést ad. A pont nélküli
maszk az egész névre vonatkozik, így a `*` minden nevet változatlanul hagy.

Az `F10` vagy a *Fa* gomb fából választja ki a könyvtárat. A sorban a `Down` megnyitja azoknak a helyeknek az
előzményeit, ahová korábban másolt.

### Mi legyen a már ott lévő fájlokkal

| Mód | Amit tesz |
|---|---|
| *Minden meglévő felülírása* | Kérdezés nélkül lecseréli őket |
| *Hozzáfűzés minden meglévőhöz* | Minden fájlt a már ott lévő végéhez fűz |
| *Kérdezés felülíráskor* | Mindegyiknél rákérdez. A válasz az összes többire is érvényessé tehető |
| *Minden meglévő kihagyása* | Békén hagyja őket, és a többit másolja |
| *Régi fájlok frissítése* | Csak akkor cserél le egy fájlt, ha a másolt újabb |

Amikor rákérdez, az *Átnevezés* segítségével más nevet adhat a másolatnak.

### Beállítások

- A *Szabad hely ellenőrzése* a másolás előtt leáll, ha a célon túl kevés a hely.
- Az *Attribútumok megtartása* megőrzi a másolatokon a jogosultságokat, a tulajdonost és az időket. Amit nem sikerült
  megőrizni, arról jelentés készül; maga a másolás ettől még sikeres.
- A *Hivatk. követése* azt másolja, amire a hivatkozás mutat, nem magát a hivatkozást.
- A *Források törlése* a másolás után törli az eredetieket, ami a másolást áthelyezéssé teszi.

A mód és a beállítások a Navigatorból való kilépésig megmaradnak.

### Futás közben

A folyamatjelző ablak a sebességet és a hátralévő időt mutatja. A *Háttér* félreteszi a másolást, hogy tovább
dolgozhasson: a menüsoron egy százalék jelenik meg, és egy kattintás rá visszahozza az ablakot. Ha a másolásnak
kérdése van, amíg a háttérben fut, a százalék mellett `?` jelenik meg, és Önre vár. A *Leállítás* rákérdez, mielőtt
abbahagyná a másolást.

A lemásolt fájlok elveszítik a jelölésüket; a kihagyott fájlok megtartják.

A `Ctrl+Z` visszavonja a másolást; lásd: [Visszavonás](#visszavonás).

## Könyvtár létrehozása

Az `F7` könyvtárat hoz létre az aktív panelen. Írjon be egy olyan utat, mint az `a/b/c`, hogy az út minden könyvtára
létrejöjjön, vagy `;`-vel elválasztott több nevet, hogy több könyvtár készüljön.

![A Könyvtár létrehozása párbeszédablak a név sorával](shots/make-directory.svg)

## Gyors átnevezés

A `Shift+F6` vagy a *Fájl > Átnevezési eszközök > Gyors átnevezés* egy kis párbeszédablakban kéri a kurzor alatti
fájl új nevét. Egy fájlt nevez át a helyén; egy fájl áthelyezéséhez vagy több fájl maszk szerinti átnevezéséhez
használja az `F6` billentyűt.

## Csoportos átnevezés

Az `Alt+A` vagy a *Fájl > Átnevezési eszközök > Csoportos átnevezés* egyetlen minta szerint nevezi át a jelölt
fájlokat. Az alsó felében lévő lista minden új nevet megmutat, mielőtt bármi történne, az alatta lévő sor pedig
megmondja, mi a hiba, ha egy név nem használható: üres név, `/` jelet tartalmazó név, két fájl azonos nevet kapna,
vagy a név már foglalt.

![A Csoportos átnevezés párbeszédablak: a maszkok, a keresés és csere, a beállítások, a számláló, valamint a régi és új nevek listája](shots/multi-rename.svg)

Az új név három lépésben készül.

**A maszkok.** A *Névmaszk* építi fel a nevet, a *Kiterjesztésmaszk* a kiterjesztést. A szöveg úgy kerül át, ahogy
van, a szögletes zárójelbe tett helyőrzők pedig behelyettesítődnek:

| Helyőrző | Jelentése |
|---|---|
| `[N]` | A régi név a kiterjesztése nélkül |
| `[N3]` | Annak harmadik karaktere |
| `[N2-5]` | Annak második–ötödik karaktere |
| `[N2-]` | A második karaktertől kezdve |
| `[N2,4]` | Négy karakter a másodiktól |
| `[N-3-]` | Az utolsó három karakter |
| `[E]` | A régi kiterjesztés, ugyanígy vágható |
| `[P]` | Annak a könyvtárnak a neve, amelyben a fájl van, ugyanígy vágható |
| `[C]` | Számláló a *Számláló*, a *Lépés* és a *Jegyek* alapján |
| `[C10+5:3]` | Számláló, amely 10-ről indul, 5-ösével lép és háromjegyű: 010, 015, 020 |
| `[Y]` `[M]` `[D]` `[h]` `[m]` `[s]` | A fájl módosításának dátuma és ideje |
| `[[]` `[]]` | Egy `[` és egy `]` |

Üres kiterjesztésmaszk esetén a név pont nélkül marad.

**Keresés és csere.** A *Keresés* és a *Csere erre* a maszkok által készített teljes névre vonatkozik.

- A *Reguláris kifejezés* a keresett szöveget reguláris kifejezésként kezeli; a cserében ekkor `\1` jelölheti a
  csoportot.
- A *Kis- és nagybetű* megkülönbözteti a nagybetűket a kisbetűktől.
- A *Csak az első találat* nevenként egy találatot cserél, nem az összeset.

**Kis- és nagybetűk.** *Változatlan*, *kisbetűs*, *NAGYBETŰS*, *Szavak Nagybetűvel* vagy *Csak az első*.

A *Nevek tisztítása* a három lépés előtt kijavítja a neveket: a nem UTF-8 bájtokat a választott *Kódlap* szerint
olvassa, a vezérlőkaraktereket `_` jelre cseréli, az egy könyvtárban csak kis- és nagybetűben eltérő neveket pedig
megszámozza.

Az a fájl, amelynek a neve ugyanaz marad, érintetlen marad. A fájlok között helyet cserélő nevek (`a`-ból `b`,
`b`-ből `a`) helyesen nevezhetők át.

### Tisztításra szoruló nevek

A *Fájl > Átnevezési eszközök > Rossz nevek kijelölése* megjelöl a panelen minden olyan fájlt, amelynek nevét a *Nevek
tisztítása* megváltoztatná: a nem érvényes UTF-8 nevet, a felbontott Unicode-alakban írt nevet, a vezérlőkaraktert
tartalmazó nevet, és azokat a neveket, amelyek egy másiktól csak a nagybetűkben térnek el. Ezután az `Alt+A` a
bejelölt *Nevek tisztítása* beállítással átnevezi őket.

## Törlés

Az `F8`, vagy üres parancssornál a `Del`, rákérdezés után törli a kijelölést. A `Shift+F8`, a `Shift+Del` vagy a
*Fájl > Egyetlen fájl törlése* a kurzor alatti fájlt törli, függetlenül attól, mi van megjelölve.

![A Törlés párbeszédablak, amely egy fájl törlésére kérdez rá, a Rekurzív törlés beállítással](shots/erase.svg)

- A *Rekurzív törlés* a könyvtárakat mindenestül törli anélkül, hogy egyenként rákérdezne.
- Az *Áthelyezés a kukába* akkor látható, ha a [Kuka](drives.md#a-kuka) használatban van. Ha nincs bejelölve, a
  fájlok véglegesen törlődnek.

*Rekurzív törlés* nélkül rákérdez a nem üres könyvtárakra és azokra a fájlokra, amelyekbe nem írhat; mindegyik
kérdés megválaszolható az összes többire is. Hogy egyáltalán mely kérdések hangzanak el, azt a beállítások
[Megerősítések](settings.md#megerősítések) oldalán lehet megadni.

Egy hosszú törlés a háttérbe küldhető, akárcsak a másolás.

## Visszavonás

A `Ctrl+Z` vagy a *Fájl > Fájlművelet visszavonása* visszavonja az utolsó fájlműveletet, újabb lenyomásra az azt
megelőzőt, legfeljebb ötvenet. Előbb megmondja, mit készül tenni, és rákérdez.

| Művelet | Amit a visszavonás tesz |
|---|---|
| Másolás, `F5` vagy beillesztés | Eltávolítja, amit a másolás létrehozott, de csak azokat a fájlokat, amelyek azóta nem változtak: a lemezen a kukába, máshol véglegesen |
| Áthelyezés, `F6` vagy kivágás és beillesztés | Visszahelyezi a fájlokat |
| Átnevezés, `F6`, `Alt+F6`, `Shift+F6` vagy `Alt+A` | Visszaadja a régi neveket |
| Törlés a [kukába](drives.md#a-kuka) | Visszaállítja a fájlokat a kukából |
| Az `F7` új könyvtára | Eltávolítja, ha még üres |

Az a fájl, amelyet egy másolás vagy áthelyezés lecserélt, végleg elveszett, és a kérdés megmondja, hány ilyen volt. A
végleges törlés, az attribútumok és a hivatkozások nem vonhatók vissza, és az archívumba vagy archívumból történő
másolás vagy áthelyezés sem. A műveletek listája a Navigator kilépéséig tart, és minden fájlkezelő ablak közösen
használja. Amíg a parancssorban szöveg van, a `Ctrl+Z` a parancssoré.

## Fájlattribútumok

Az `Alt+E` megváltoztatja a kijelölés attribútumait. Csak az alkalmazódik, amit megváltoztat, így a más tekintetben
eltérő fájlok megtartják eltéréseiket. A *Rekurzívan* a könyvtárakban lévő mindenre is alkalmazza a változtatást.

![A Fájlattribútumok párbeszédablak Mód oldala: a jogosultsági bitek, az oktális mód, a felhasználó, a csoport és a dátum](shots/file-attributes.svg)

- A *Mód* a jogosultságokat tartalmazza: az olvasás, írás és futtatás rácsát a tulajdonos, a csoport és mások
  számára, ugyanezt oktális számként, a tulajdonost és a csoportot, valamint a dátumot és az időt. A rácsban az `R`,
  a `W` és az `X` egy egész sort jelöl be.
- Az *ACL* a móden túli hozzáférés-vezérlési bejegyzéseket listázza, és felvesz, szerkeszt és eltávolít ilyeneket.
- Az *Xattrs* a kiterjesztett attribútumokat listázza.
- A *Jelzők* a fájlrendszer jelzőit tartalmazza, például a módosíthatatlant és a csak hozzáfűzést.

Ha egy mezőben `?` látszik, a fájlok ott eltérnek; hagyja érintetlenül, hogy minden fájl úgy maradjon, ahogy van.

### ACL-bejegyzések

Az *ACL* oldalon a *Hozzáadás* és a *Szerk.* egy bejegyzést nyit meg. A *Típus* megmondja, hogy felhasználót vagy
csoportot nevez-e meg, a *Név* kiválasztja, melyiket, a *Jogok* pedig *Olvasás*, *Írás* és *Futtatás*. Az
*Alapértelmezett, új fájlokhoz* a bejegyzést egy könyvtár alapértelmezett bejegyzésévé teszi: amit a könyvtárban
létrehoznak, örökli.

### Kiterjesztett attribútumok

Az *Xattrs* oldalon a *Hozzáadás* és a *Szerk.* egy attribútumot nyit meg, annak *Név* és *Érték* mezőjével. Az érték
szöveg, vagy `0x` után hexadecimális számjegyek, vagy `0s` után base64. Az érték köré tett idézőjelek szövegként
tartják meg.

## Hivatkozások

A `Shift+F5` a megadott könyvtárban hivatkozásokat készít a kijelölésre.

![A Hivatkozás létrehozása párbeszédablak: hová kerül a hivatkozás, szimbolikus vagy merev, és a Relatív hivatkozás beállítás](shots/links.svg)

- A *Szimb. hivatkozás* egy kis fájlt hoz létre, amely az eredeti útját tárolja. Mutathat könyvtárra és másik lemezre
  is.
- A *Merev hivatkozás* egy második nevet ad a fájlnak. Csak fájlokra működik, és csak ugyanazon a fájlrendszeren.
- A *Relatív hivatkozás* a hivatkozáshoz képest relatív utat ír, így a hivatkozás és az eredeti együtt mozgatható.
  Csak a szimbolikus hivatkozásokra vonatkozik.

A *Fájl > Hivatkozások* menüben több is van: annak szerkesztése, hová mutat egy hivatkozás, a hivatkozások relatívvá
vagy abszolúttá tétele, a tört hivatkozások megjelölése, és egy merev hivatkozásokkal rendelkező fájl összes nevének
megjelenítése.

### Hová mutatnak a hivatkozások

A *Fájl > Hivatkozások > Hivatkozás céljának szerkesztése* a kijelölt szimbolikus hivatkozásokat módosítja.

- Egy kijelölt hivatkozásnál egy sor tartalmazza a célját, amelyet szerkeszthet. A *Relatív hivatkozás* az új célt a
  hivatkozáshoz képest relatívan írja.
- Többnél a *Keresés* és a *Csere erre* minden cél ugyanazon részét módosítja, amire egy áthelyezett fának szüksége
  van.

A *Relatívvá tétel* és az *Abszolúttá tétel* minden kijelölt hivatkozás célját a másik módon írja át, ugyanarra a
fájlra mutatva. A *Tört hivatkozások kijelölése* megjelöl a panelen minden hivatkozást, amely sehová sem mutat: ezeket
`!` jelöli a listában, ha az ikonok nélkül jelenik meg.

### Egy fájl minden neve

Egy merev hivatkozásokkal rendelkező fájlnak több neve van, akár különböző könyvtárakban. A *Fájl > Hivatkozások >
Merev hivatkozások mutatása* megkeresi a kurzor alatti fájl minden nevét a fájlrendszerén, és felsorolja őket a
panelen, ahogyan a [Fájl keresése](panels.md#fájl-keresése) felsorolja, amit talált; a `..` soron az `Enter` visszavisz.
Az olvasásra nem engedélyezett könyvtárakat kihagyja, így kevesebb név kerülhet elő, mint amennyi a fájlnak van. A
részletes nézet *Hivatkozások* oszlopa mutatja, hány neve van egy fájlnak.

## Darabolás és egyesítés

A *Fájl > Darabolás/egyesítés* a kurzor alatti fájlon dolgozik, és a fájl neve dönti el, a kettő közül melyiket
végzi.

### Darabolás

Bármely közönséges fájl `NAME.001`, `NAME.002` stb. nevű darabokra bomlik a megadott könyvtárban.

![A Fájl darabolása párbeszédablak: hová kerülnek a darabok, egy darab mérete és az ellenőrzőösszeg-fájl beállítás](shots/split.svg)

- A *Darab mérete* az egyes darabok mérete: bájtszám, vagy egy szám `K`, `M` vagy `G` utótaggal, például `100M` vagy
  `1.44M`.
- Az *Ellenőrzőösszeg-fájl írása (.crc)* egy `NAME.crc` fájlt is ír, amely a fájl nevét, méretét és ellenőrzőösszegét
  tartalmazza. Ezzel az egyesített fájl ellenőrizhető.

Az egy darabnál nem nagyobb fájl nem darabolódik. A Total Commander, a Double Commander és a 7-Zip is egyesíteni tudja
ezeket a darabokat.

### Egyesítés

Egy darabon (`NAME.001`) vagy egy készlet `NAME.crc` fájlján a parancs a megadott könyvtárban újra összerakja a
fájlt. Sorban olvassa a darabokat, amíg valamelyik hiányzik. `.crc` fájllal az eredményt is ellenőrzi; ha az
ellenőrzőösszeg nem egyezik, a fájl megmarad, és erről értesítést kap.

## UU-kódolás és -dekódolás

Az UU-kódolás bármely fájlt egyszerű szöveggé alakít, amely elküldhető oda, ahol csak szöveg engedélyezett.

### Kódolás

A `Ctrl+F7` a kurzor alatti fájlt `NAME.uue` fájlba kódolja. Egy nagy fájl szakaszokban íródik ki, mindegyik külön
fájlba.

![Az UU-kódolás párbeszédablak: a kiírandó fájl, az előtagok, az ellenőrzés szintje, a szakaszonkénti sorok és a sorvégek](shots/uu-encode.svg)

- Az *Előtagok* sorokat tesznek az adatok elé: a fájl dátumát és idejét, a használt karaktertáblát és statisztikát.
- Az *Ellenőrzés szintje* ellenőrzőösszegeket ad hozzá, hogy dekódoláskor a sérülés kideríthető legyen: egyet sem, az
  egész fájlra, minden szakaszra, minden sorra, vagy a 64 bitest.
- A *Sorok szakaszonként* azt adja meg, hány adatsor kerül egy szakaszba.
- A *Cél formátuma* a sorvégeket választja ki: DOS-os vagy UNIX-os módon.

### Dekódolás

A `Ctrl+F8` a kurzor alatti fájlt a megadott könyvtárba dekódolja. Egy fájl több kódolt fájlt és azok szakaszait is
tartalmazhatja, tetszőleges sorrendben.

- A *Meglévő fájlok ellenőrzése* rákérdez, mielőtt lecserélne egy már ott lévő fájlt.
- A *Hibák mutatása* minden, az adatokban talált hibát megjelenít.
- A *Sérült fájlok megtartása* akkor is kiír egy fájlt, ha az adatai sérültek.

## Ellenőrzőösszegek

Egy ellenőrzőösszeg-lista minden fájl kivonatát tartalmazza, hogy a fájlok később ellenőrizhetők legyenek sérülésre
vagy változásra.

![Az Ellenőrzőösszegek számítása párbeszédablak: öt algoritmus, egy lista vagy fájlonként egy lista, és a lista neve](shots/checksums.svg)

A *Fájl > Kódolás > Ellenőrzőösszegek > Számítás* kiszámítja a jelölt fájlok és a jelölt könyvtárakban lévő minden
fájl kivonatát.

- Az *Algoritmus* lehet *MD5*, *SHA-1*, *SHA-256*, *SHA-512* vagy *BLAKE2b*.
- Az *Egy lista minden fájlnak* egyetlen listát ír, a *Lista* sorban megadott névvel. A *Minden fájlnak saját lista*
  minden fájl mellé ír egy listát.

Az *Ellenőrzés* beolvassa a jelölt listákat vagy a kurzor alatti listát, újra kiszámítja a bennük megnevezett fájlok
kivonatát, és jelenti, hány egyezett. Az el nem egyező vagy hiányzó fájlok a *Problémák* alatt szerepelnek.

A listák ugyanazok, amelyeket az `md5sum`, a `sha256sum` és rokonaik írnak és ellenőriznek, így bármelyik oldal
ellenőrizheti a másikét. Egy lista algoritmusát a neve árulja el, például `.sha256sum`, `.sha256` vagy `SHA256SUMS`,
különben pedig a kivonatainak hossza.

## Titkosítás

A *Fájl > Kódolás > Titkosítás* GnuPG-vel (`gpg`) vagy `age`-dzsel titkosít és fejt vissza fájlokat. A nem telepített
program szürke.

![A Fájlok titkosítása párbeszédablak: a program, egy jelmondat vagy a címzettek kulcsai, és két beállítás](shots/encryption.svg)

A *Titkosítás* a jelölt fájlokon és a jelölt könyvtárakban lévő mindenen dolgozik. Minden fájl önmaga mellé íródik
`NAME.gpg` vagy `NAME.age` néven.

- A *Program* lehet *GnuPG (gpg)* vagy *age*.
- A *Módszer* lehet *Jelmondat*, amelyet kétszer kell beírni, vagy *Címzettek kulcsai*. A címzetteket szóköz választja
  el: gpg esetén kulcsazonosítók vagy ujjlenyomatok, age esetén kulcsok vagy kulcsfájlok. A *Kulcsok* a gpg kulcsai
  közül választ.
- Az *ASCII armor* szövegként írja ki a titkosított fájlokat; a gpg ezeket `NAME.asc` néven menti.
- Az *Eredetik törlése* minden fájlt eltávolít, amint titkosított másolata elkészült.

A *Visszafejtés* a jelölt titkosított fájlokon vagy a kurzor alatti fájlon dolgozik, és mindegyiket önmaga mellé írja
vissza, a végződés nélküli néven. Jelmondatot csak akkor kér, ha egy fájlnak szüksége van rá, és egyszer, mindegyikre.

## Szöveg átalakítása

A *Fájl > Kódolás > Szöveg átalakítása* a jelölt szövegfájlokat vagy a kurzor alattit más kódolással vagy más
sorvégekkel írja újra. Minden fájl a helyén változik.

![A Szövegfájlok átalakítása párbeszédablak: a kiírás kódolása, a más fájlok olvasásának módja és a sorvégek](shots/convert-text.svg)

- A *Kódolás* az a kódolás, amellyel a fájlok kiíródnak.
- A *Nem UTF-8 olvasása mint* az a kódolás, amelyet egy nem UTF-8 és bájtsorrendjel nélküli fájlnál feltételez. Ha
  nincs kiválasztva, az ilyen fájl érintetlen marad.
- *Sorvégek*: *Minden sor megtartása*, *LF (Unix)*, *CRLF (DOS, Windows)* vagy *CR (klasszikus Mac)*.
- Az *Idők megtartása* minden újraírt fájlnak visszaadja a korábbi idejét.

A binárisnak látszó fájl, az a fájl, amelynek szövegét a választott kódolás nem tudja kiírni, és a nagyon nagy fájl
érintetlen marad, és megtudja, miért. Az a fájl, amely változatlanul jönne ki, nem íródik ki.

## Megnyitás ezzel

A *Fájl > Megnyitás ezzel* a kurzor alatti fájlt az asztal egyik alkalmazásában nyitja meg, a típusát kezelő
alkalmazások listájából választva, elöl a szokásossal.

- A *Más alkalmazások* minden más telepített alkalmazást felsorol.
- Az *Alapértelmezetté tétel* kiválasztja, mely alkalmazásban nyíljon meg a típus ezentúl, és semmit nem nyit meg.
- A *Parancs* egy saját parancssort kér. Benne a `!.!` a fájlt jelöli; nélküle a fájl neve a végére kerül. A parancs a
  konzolban fut, és minden kiterjesztés megőrzi a használt parancsok előzményeit.

Ehhez az asztal `gio` parancsa vagy a KDE eszközei szükségesek; lásd az *Asztal-integráció* beállítást a beállítások
[Kommunikáció](settings.md#kommunikáció) oldalán. A kiszolgálón lévő fájlt előbb letölti. Amit egy alkalmazás
megváltoztat, az nem kerül vissza; amit egy *Parancs* változtat meg, az igen, a parancs befejeződése után.

Az `Enter` azon a fájlon, amelyet az `extensions.ini` egyetlen bejegyzése sem kezel, szintén az asztal alkalmazásában
nyitja meg, amíg a [Fájlpanelek](settings.md#fájlpanelek) oldalon a *Más fájlok az asztalnak* be van jelölve.

## Nyomtatás

A `Ctrl+F9` vagy a *Fájl > Nyomtatás* rákérdezés után kinyomtatja a kijelölt fájlokat. Ezek az `lp`, vagy ahol nincs
`lp`, az `lpr` révén jutnak el a rendszer nyomtatójához, amelyek a `$PRINTER` nyomtatóra vagy az alapértelmezett
nyomtatóra nyomtatnak. A könyvtárakat kihagyja, és minden fájl jelölése megszűnik, amint a nyomtatóhoz került. A
szerkesztő az `F8` billentyűvel nyomtatja ki a szövegét.
