# A szerkesztő

Az `F4` megnyitja a kurzor alatti fájlt a szerkesztőben. Minden parancs megtalálható a *Szerkesztés* menüben is,
amely a menüsoron van, amíg egy szerkesztő nyitva van.

![A szerkesztő egy Python-fájlon: a szöveg színezve, az alsó kereten a sor, az oszlop, a sorvég és a kódolás](shots/editor.svg)

## Billentyűk

| Billentyű | Mit csinál |
|---|---|
| `F2` | Mentés |
| `Shift+F2` | Mentés más néven |
| `Ctrl+F4` | A szerkesztő bezárása; ha a szöveg megváltozott, előbb rákérdez |
| `Alt+Backspace` | Visszavonás |
| `Alt+Shift+Backspace` | Újra |
| `Ctrl+Y` | A sor törlése |
| `Ctrl+Backspace` | A balra álló szó törlése |
| `Ctrl+N` | Sor beszúrása |
| `F7`, `Ctrl+F7` | [Keresés és csere](#keresés-és-csere) |
| `Alt+G` | [Ugrás egy sorra](#ugrás-egy-sorra) |
| `Alt+PgUp` | A korábban szerkesztett fájlok listája |

## Fájl megnyitása

| Billentyű vagy menüpont | Mit nyit meg |
|---|---|
| `F4` | A kurzor alatti fájlt |
| `Alt+F4`, `Ctrl+K`, *Fájl > Szerk. > Másik szerkesztő* | A kurzor alatti fájlt a másik szerkesztőben: lásd lent |
| `Shift+F4`, *Fájl > Szerk. > Új fájl szerkesztése* | Egy [fájlmezőben](dialogs.md#fájl-kiválasztása) megadott fájlt. A még nem létező név mentéskor jön létre |
| *Fájl > Szerk. > Megnyitás* | Egy fájlmezőben kiválasztott fájlt, fájlkezelő nélkül. A még nem létező név mentéskor jön létre |
| `Alt+PgUp` | Egy fájlt a korábban szerkesztett fájlok listájából |

Az `F4` a Navigator szerkesztőjét használja, a *Másik szerkesztő* pedig egy másik programot: azt, amelyet az
`editors.ini` a fájlhoz megnevez ([fájltársítások](user-menu.md#fájltársítások)), ennek hiányában a terminálban
telepített szerkesztők listáját, például a `vim`-et vagy a `nano`-t, és a kiválasztott a saját ablakában fut. Ha a
beállítások [Rendszer](settings.md#rendszer) oldalán a *Belső szerkesztő* nincs bejelölve, a két billentyű helyet
cserél: az `F4` az `editors.ini` programját futtatja, ennek hiányában az `$EDITOR`-t, a *Másik szerkesztő* pedig a
Navigator szerkesztőjét használja. A `Ctrl+K` azért van, mert sok ablakkezelő az `Alt+F4`-re bezárja a terminált.

Könyvtáron az `F4` a könyvtár [fájlattribútumait](file-operations.md#fájlattribútumok) nyitja meg.

A korábban szerkesztett fájl ott nyílik meg, ahol legutóbb abbahagyta.

## Blokkok és a vágólap

Blokk kijelöléséhez tartsa lenyomva a `Shift` billentyűt a kurzor mozgatása közben, vagy húzza az egeret.

| Billentyű | Mit csinál |
|---|---|
| `Ctrl+Ins`, `Ctrl+C` | A blokk másolása |
| `Shift+Del`, `Ctrl+X` | A blokk kivágása |
| `Shift+Ins`, `Ctrl+V` | Beillesztés |
| `Ctrl+Del` | A blokk törlése |
| `Alt+Shift+I`, `Alt+Shift+O` | A blokk behúzása, illetve a behúzás csökkentése |
| `Alt+Shift+U`, `Alt+Shift+L` | A blokk nagybetűssé, illetve kisbetűssé alakítása |
| `Alt+T` | A blokk sorainak rendezése |
| `Alt+H` | A blokk elrejtése vagy megjelenítése |

A [Másolás és beillesztés](clipboard.md) oldal elmagyarázza, hogy a másoló és beillesztő billentyűk közül melyik
melyik terminálban működik.

A *Beállítások* almenü ennek az ablaknak a viselkedését állítja, például az automatikus behúzást, a sorszámokat és
a szintaxiskiemelést. Hogy egy új szerkesztő mivel indul, azt a beállítások
[Szerkesztő/megjelenítő](settings.md#szerkesztőmegjelenítő) oldala határozza meg.

## Keresés és csere

Az `F7` szöveget keres, a `Ctrl+F7` lecseréli. A `Shift+F7` megismétli az utolsó keresést, a cserét is beleértve.

A párbeszédablak egy tippel nyílik meg arra, amit keres: a kijelölt szöveggel, ha az egy sorban van, egyébként a
kurzor alatti szóval.

![A szerkesztő Csere párbeszédablaka: a keresett szöveg, az új szöveg, a beállítások, az irány, a hatókör és a kezdőpont](shots/editor-replace.svg)

- A *Szöveg* a keresendő szöveg. A sorban a `Down` megnyitja a korábbi keresések előzményeit.
- Az *Új szöveg* cserénél az, amit a találat helyére kell tenni.

### Beállítások

- A *Kis- és nagybetű* megkülönbözteti a nagybetűket a kisbetűktől.
- A *Csak egész szavak* kihagyja azt a találatot, amely egy hosszabb szó része.
- A *Kérdezés cserénél* minden csere előtt rákérdez: *Igen*, *Nem*, *Mind* erre és minden továbbira, vagy *Mégse*.

### Hol keressen

- *Irány*: *Előre* a szöveg vége felé, vagy *Vissza* az eleje felé.
- *Hatókör*: a *Globális* a teljes szövegben keres, a *Kijelölt szöveg* csak a kijelölt blokkban.
- *Kezdőpont*: a *Teljes hatókör* a hatókör elejéről indul, *A kurzortól* a kurzortól.

### Csere

Az *OK* az első találatot cseréli le. A *Mindet cseréli* mindegyiket, és közli, hányat cserélt le. Minden csere
külön-külön visszavonható.

### A keresősáv

A `Ctrl+F` és a `Ctrl+R` párbeszédablak helyett egy sávot nyit meg a szerkesztőablakon belül. Gépelés közben keres,
a képernyőn minden találatot kiemel, és reguláris kifejezéssel is tud keresni.

## Ugrás egy sorra

![Az Ugrás sorra párbeszédablak, a sorában a legutóbb beírt számmal, a 120-szal](shots/go-to-line.svg)

Az `Alt+G` bekér egy sorszámot, és a kurzort arra a sorra viszi. A sorok számozása 1-től kezdődik. A párbeszédablak
a legutóbb beírt számmal nyílik meg.

## Margók

![A Margók párbeszédablak: a bal margó 0, a jobb margó 72, a bekezdés behúzása 4](shots/margins.svg)

A *Szerkesztés > Bekezdés > Margók* azt a három számot állítja be, amelyek között a bekezdések formázása történik.
Csak erre a szerkesztőablakra vonatkoznak; a kezdőértékek a szerkesztő beállításaiból származnak.

- A *Bal margó* az az oszlop, amelynél minden sor kezdődik.
- A *Jobb margó* az utolsó oszlop, ameddig egy sor érhet.
- A *Bekezdés* az az oszlop, amelynél a bekezdés első sora kezdődik.

Egy bekezdés formázásához jelölje ki blokként, és nyomja meg az `Alt+J`-t a sorkizáráshoz, az `Alt+L`-t a bal
margóhoz, az `Alt+R`-t a jobb margóhoz igazításhoz, vagy az `Alt+C`-t a középre igazításhoz. A teljes blokk egy
bekezdésnek számít.

## Szintaxiskiemelés

A szerkesztő és a megjelenítő egy program, egy weboldal, egy konfigurációs fájl és sok más fájl szövegét aszerint
színezi, hogy melyik rész mi. Hogy egy fájl milyen színezést kap, azt a neve dönti el a `highlight.ini` fájlban, egy
ismert kiterjesztés nélküli szkriptnél pedig az első sora, például `#!/bin/sh`: a *Beállítások > Kiemelésfájl
szerkesztése* ezt a fájlt nyitja meg a szerkesztőben.

```ini
[*.conf]
lexer = ini

[*.txt]
lexer = none
autowrap = on
right_margin = 72
```

- Minden szakasz egy [fájlmaszk](panels.md#fájlmaszkok). Az első szakasz, amely illeszkedik a fájlra és megnevez egy
  `lexer`-t, választja ki a nyelvet; azt a fájlt, amelyet egyik szakasz sem fog meg, a Pygments próbálja kitalálni.
- A `lexer` a nyelvet nevezi meg, ahogyan a Pygments nevezi (a `python3 -m pygments -L lexers` felsorolja őket). A
  `none` semmit sem színez; az `auto` a névből és a tartalomból hagyja kitalálni a Pygmentsnek.
- Egy szakasz a szerkesztő beállításait is megadhatja ezekhez a fájlokhoz, azokkal a nevekkel, amelyekkel a
  `navigator.ini` `[editor]` szakaszában szerepelnek: `auto_indent`, `insert_tabs`, `line_numbers`, `soft_wrap`,
  `autowrap`, `right_margin`, `line_ending` és mások. Mindegyik az első olyan illeszkedő szakaszból jön, amely
  beállítja. A fájl saját megjegyzései mindet felsorolják. A korábban szerkesztett fájl megtartja azokat a
  beállításokat, amelyekkel legutóbb otthagyta.

Egyetlen ablakra a *Szerkesztés > Fájltípus* (`Ctrl+Shift+H`) másik nyelvet választ, a
*Szerkesztés > Beállítások > Szintaxiskiemelés* pedig ki- és bekapcsolja a színezést. A színek a témából származnak.

## Osztott előnézet

A *Szerkesztés > Beállítások > Osztott előnézet* (`Ctrl+Shift+P`, vagy az alsó kereten a `‖`) egy Markdown- vagy
HTML-fájlt a szövege jobb oldalán formázva mutat, ahogyan az `F3` [formázott nézete](viewer.md#amit-különlegesen-mutat)
mutatja, és gépelés közben frissen tartja. A formázott oldal követi a szöveget: a teteje az a rész, amelyben a
képernyőn látható első sor van. A kettő közötti vonal húzásával bármelyik oldal szélesebbé tehető; dupla kattintás
ismét egyenlően osztja fel őket. Más fájloknál a menüpont szürke. A fájl ismét úgy nyílik meg, ahogyan a felosztást
hagyta.

![A szerkesztő egy Markdown-fájlon: bal oldalon a szöveg, jobb oldalon ugyanaz a jegyzet formázva](shots/editor-preview.svg)

## Nyelvi kiszolgálók

A nyelvi kiszolgáló olyan program, amely egy nyelvet ért -- Pythont, C-t, Rustot, Gót, TypeScriptet és másokat --,
és megmondja, mi a hiba egy szövegben, miközben írják. Ha a *Szerkesztés > Beállítások > Nyelvi kiszolgáló* be van
kapcsolva, a szerkesztő megnyitja a szöveget a fájl fajtájához tartozó kiszolgálón, elküldi neki, amit gépel, és
aláhúzza, amit a kiszolgáló jelez. Ha a *Sorszámok* be van kapcsolva, a szám melletti jel mutatja a sort: hiba,
figyelmeztetés vagy megjegyzés.

A kiszolgáló a szövegben szereplő neveket is ismeri: hol van mindegyik definiálva, hol használják, és mi az.

| Billentyű | Mit csinál |
|---|---|
| `Alt+Down` | Ugrás a következő problémára, a végén körbe az elsőre; az üzenete futólag megjelenik |
| `Alt+Up` | Ugrás az előzőre |
| `F12` | Ugrás oda, ahol a kurzor alatti név definiálva van, és ha másik fájlban van, megnyitja -- projektben a projekt ablakának egy lapján; ha több hely van, egy párbeszédablak kínálja fel őket |
| `Shift+F12` | Minden hely, ahol a kurzor alatti nevet használják, egy párbeszédablakban; az egyiket kiválasztva odaugrik |
| `Ctrl+Alt+Left` | Vissza oda, ahonnan az utolsó `F12` vagy hivatkozás elvitte; ismét megnyomva az azt megelőzőre |
| `Ctrl+Shift+I` | Amit a kiszolgáló a kurzor alatti névről mond -- a típusa, a dokumentációja --, mellette, a következő billentyűig |
| `Ctrl+Space` | A kurzorhoz illeszthető nevek egy párbeszédablakban alatta; gépeléssel szűkül a lista, az `Enter` a kiválasztottat teszi az elkezdett név helyére. Ha csak egy van, azonnal bekerül |
| `Ctrl+Shift+Space` | A hívás, amelyben a kurzor áll: a paraméterei, a gépelés alatt álló kiemelve |
| `Ctrl+Alt+L` | A szöveg elrendezése úgy, ahogyan a kiszolgáló teszi: behúzások, szóközök, sortörések. Kijelölt blokk esetén csak annak sorai, ha a kiszolgáló képes rá |
| `Shift+F6` | A kurzor alatti név átnevezése: bekéri az új nevet, majd mindenhol megváltoztatja, ahol használják |
| `Alt+Enter` | Amit a kiszolgáló itt felajánl -- a kurzor alatti probléma javítása, az importok rendezése -- egy párbeszédablakban; az egyiket kiválasztva végrehajtja |

Amit ezek megváltoztatnak, az a szerkesztőben változik meg, sosem közvetlenül a lemezen: ha a változás olyan fájlt
érint, amely nincs megnyitva, az a saját ablakában nyílik meg, a szöveg megváltoztatva és mentetlenül, így
megnézheti és mentheti -- vagy ott visszavonhatja, fájlonként egy lépésben. Ha egy kiegészítéshez import kell, azt
is magával hozza, ugyanabban a visszavonási lépésben.

Mindez részben magától is megjelenik gépelés közben: egy `.` után megnyílik a nevek listája, egy `(` után pedig a
hívás paraméterei a kurzor mellett látszanak, és a vesszők begépelésekor egyikről a másikra követik -- hogy mely
karakterek váltják ki ezt, azt a kiszolgáló dönti el.

Mindegyik megtalálható a *Szerkesztés > Nyelvi kiszolgáló* menüben, és a szövegben jobb kattintásra a *Nyelvi
kiszolgáló eszközei* menüben, a *Problémák* menüponttal (`Ctrl+Alt+P`) együtt, amely egy párbeszédablakban minden
problémát felsorol, hogy egyet kiválaszthasson. Ha az egeret egy aláhúzott szón tartja, annak üzenete is megjelenik.
A `Ctrl+Shift+I` és a `Ctrl+Shift+Space` csak olyan terminálban jut el a Navigatorhoz, amely ismeri a kitty
billentyűzetprotokollt; máshol használja a menüt.

Egy új szerkesztőben a beállítás ki van kapcsolva; a *Beállítások > Konfiguráció > Szerkesztő/megjelenítő*
párbeszédablak *Nyelvi kiszolgáló* jelölőnégyzete mindegyikben bekapcsolja. Hogy melyik fájlhoz melyik kiszolgáló
fut, azt az `lsp.ini` adja meg a `navigator.ini` mellett, amelyet a *Beállítások > Nyelvi kiszolgálófájl
szerkesztése* nyit meg:

```ini
[*.py;*.pyi]
command = pylsp
language = python
roots = pyproject.toml;setup.py;.git
```

- Minden szakasz egy [fájlmaszk](panels.md#fájlmaszkok); az első, amely illeszkedik a fájlra, választja ki a
  kiszolgálót.
- A `command` a kiszolgáló parancssora. Ha üres vagy `none`, azokhoz a fájlokhoz nincs kiszolgáló.
- A `language` a nyelv neve, ahogyan a kiszolgálók ismerik.
- A `roots` azokat a fájlokat vagy mappákat nevezi meg, amelyek egy projekt legfelső mappáját jelölik; a fájl
  mappájától felfelé keresi őket. Egy kiszolgáló projektenként egyszer indul, a projekt minden fájlja közösen
  használja, és egy perccel az utolsó fájl bezárása után leáll.

A fájl felsorolja a szokásos kiszolgálókat: `pylsp`, `clangd`, `rust-analyzer`, `gopls`,
`typescript-language-server`, `bash-language-server`, `lua-language-server` és `jdtls`. Ezek nem részei a
Navigatornak: telepítse azokat, amelyekre szüksége van. A nem telepített kiszolgálóról egyszer szól, amikor egy fájl
először kéri. Csak a lemezen lévő fájlok nyílnak meg kiszolgálón; a távoli meghajtón vagy archívumban lévő fájl
szerkesztése a korábbiak szerint történik.

## Projektek

![Egy projekt: bal oldalon a mappa fája, két fájl lapokon, és a második szövege](shots/project.svg)

A *Fájl > Projektek > Megnyitás* egy mappát választ ki egy [fából](trees.md#könyvtárváltás), és projektként nyitja
meg: egy szerkesztőablak, bal oldalon a mappa fájljainak fájával, a szöveg fölött pedig minden megnyitott fájlhoz egy
lappal. A mappa lehet a lemezen vagy bárhol, ahová egy panel elér, például SFTP-kiszolgálón, archívumban vagy
konténerben; egy másik meghajtón lévő fájlt a Navigator letölt, és mentéskor visszateszi, ahogyan az `F4` is teszi
ott.

| Billentyű vagy egér | Mit csinál |
|---|---|
| `Enter` vagy dupla kattintás egy fájlon a fában | Megnyitja egy lapon, vagy előrehozza a lapját |
| `Enter` egy könyvtáron, `+`, `-` | Az ág kinyitása vagy becsukása |
| `Alt+F1` | Váltás a fa és a szöveg között |
| `Ctrl+Tab`, `Ctrl+Shift+Tab` | A következő lap, az előző lap |
| Kattintás egy lapon | Megmutatja a fájlját |
| Kattintás egy lap `×` jelén | Bezárja; ha a szöveg megváltozott, előbb rákérdez |
| Egy lap húzása | Áthelyezi a lapsávon |
| Jobb kattintás egy lapon | *Bezárás*, *Összes bezárása*, *A többi bezárása* |
| A fa és a szöveg közötti vonal húzása | Szélesebbé vagy keskenyebbé teszi a fát; dupla kattintás visszaállítja |
| `Ctrl+R`, `Ctrl+H` a fában | A fa újraolvasása; a pontfájlok megjelenítése vagy elrejtése |

Minden lap megtartja a saját kurzorát, blokkját, jelzőit és visszavonási előzményeit, és az `F2`, a keresés és a
*Szerkesztés* menü a megjelenített lapon működik. A `Ctrl+F2` minden megváltozott lapot ment. Az ablak bezárásakor
sorban rákérdez minden megváltozott fájlra.

A *Fájl > Projektek > Lista* a korábban megnyitott projekteket sorolja fel, a legújabbal kezdve, ahogyan a korábban
szerkesztett fájlok listája (a `Space` rögzít egyet, a `Delete` elfelejti). A projekt ismét úgy nyílik meg, ahogyan
hagyta: a lapjaival, a megjelenített lappal, minden fájl helyével, a fa szélességével és nyitott ágaival. Az utolsó öt
megnyitott projekt a *Projektek* menü végén is szerepel, `1`-től `5`-ig számozva.
