# Eszközök

## Folyamatlista

Az *Eszközök > Folyamatlista* a futó folyamatokat mutatja.

![A Folyamatlista ablak: nyolc folyamat a felhasználójukkal, állapotukkal, CPU-részesedésükkel, memóriájukkal és parancsukkal](shots/process-list.svg)

| Billentyű | Mit csinál |
|---|---|
| Gépelés, `F4` | A lista szűrése azokra a folyamatokra, amelyek parancsa, neve, felhasználója vagy száma tartalmazza a szöveget; az `Esc` törli |
| `Ctrl+T` | A folyamatok mutatása szülők és gyermekek fájaként |
| `Ctrl+H` | Csak a saját folyamatok mutatása |
| `Ctrl+P`, `Ctrl+U`, `Ctrl+E`, `Ctrl+L`, `Ctrl+Z`, `Ctrl+N` | Rendezés szám, felhasználó, állapot, CPU-terhelés, memória, parancs szerint |
| `Left`, `Right` | A hosszú parancsok görgetése |
| `F3` | Egy folyamat részleteinek mutatása |
| `F7` | Egy választott szignál küldése |
| `F8`, `Del` | A folyamat leállítása, rákérdezés után |
| `Ctrl+R` | A lista újraolvasása |

Egy oszlop címére kattintva aszerint rendez. Ha egy szignál küldését jogosultság hiányában elutasítja a rendszer, a
Navigator felajánlja, hogy rootként küldje el.

## Szolgáltatások

Az *Eszközök > Szolgáltatások* felsorolja a rendszer szolgáltatásait, és vezérli őket a systemd, az OpenRC, a runit
vagy a SysVinit segítségével.

![A Szolgáltatások ablak: hét egység az állapotukkal, és hogy elindulnak-e rendszerindításkor](shots/services.svg)

| Billentyű | Mit csinál |
|---|---|
| `Enter` | Egy szolgáltatás részleteinek mutatása |
| `F3` | A naplójának mutatása és követése |
| `F4` | A konfigurációjának szerkesztése |
| `F5`, `F6`, `F7` | Indítás, újraindítás, újratöltés |
| `F8`, `Del` | Leállítás, rákérdezés után |
| `Ctrl+E`, `Ctrl+D` | A rendszerindításkori indítás engedélyezése és letiltása |
| `Ctrl+U` | A saját szolgáltatások mutatása |
| `Ctrl+A` | Minden típusú egység mutatása |
| `Ctrl+S` | A lista szűrése |
| `Ctrl+R` | A lista újraolvasása |

Egy rendszerszolgáltatás módosításához általában root szükséges, amit a Navigator felajánl.

## Rendszerfigyelő

Az *Eszközök > Rendszerfigyelő* mutatja az egyes processzorok terhelését, a használt memóriát és cserehelyet,
valamint a gép által jelentett hőmérsékleteket és ventilátor-fordulatszámokat.

![A Rendszerfigyelő ablak: egy sáv minden processzorhoz, a memóriához és a cserehelyhez, valamint két hőmérséklet](shots/system-monitor.svg)

## A környezet szerkesztése

Az *Eszközök > Környezet szerkesztése* mutatja azokat a környezeti változókat, amelyeket a Navigatorból indított
programok megkapnak, és lehetővé teszi a módosításukat.

![A Környezeti változók szerkesztője: a változók egy listában és a kurzor alatti változó értéke](shots/environment.svg)

- A *Változók* a neveket sorolja fel. A kurzor alatti változó értéke az *Érték* sorban látható, ahol szerkesztheti.
- Az *Átnevezés* más nevet ad a változónak.
- A *Hozzáfűzés* új változót ad hozzá.
- A *Törlés* eltávolítja a kurzor alatti változót.
- Az *OK* megtartja a módosításokat; a *Mégse* mindet elveti.

A módosítások ettől kezdve jutnak el a Navigator által indított programokhoz: a külső megjelenítőhöz és
szerkesztőhöz, a felhasználói menü parancsaihoz és a konzol parancsértelmezőjéhez. A Navigatorból való kilépésig
érvényesek.

## Rendszerinformáció

Az *Eszközök > Rendszerinformáció* megmutatja, milyen a gép: az *Alaplap* és a processzor, a *Lemezmeghajtók*, a
*Memória*, az *Egyéb* alatt pedig a rendszer, a kernele, a gép neve és az, hogy mióta fut.

![A Rendszerinformáció párbeszédablak: az alaplap, a lemezek, a memória és a rendszer](shots/system-information.svg)

## Naptár

Az *Eszközök > Naptár* egy hónapot mutat, a mai napot megjelölve. A hetek alatt a kurzor alatti nap ki van írva az
[Ország](settings.md#ország) beállítások dátumformátumában.

![A Naptár ablak 2026 januárjával](shots/calendar.svg)

| Billentyű | Mit csinál |
|---|---|
| Nyilak | Mozgás napról napra |
| `PgUp`, `PgDn` | Az előző és a következő hónap |
| `Ctrl+PgUp`, `Ctrl+PgDn` | Az előző és a következő év |
| `M`, `Y` | Egy hónap vagy egy év kiválasztása listából |
| `T` | Ugrás a mai napra; ugyanezt teszi az *Ugrás a mai napra* gomb |
| `C` | Váltás a másik naptár és a Gergely-naptár között |
| `Esc` | A naptár bezárása |

A *Naptár* menüben ugyanezek a parancsok vannak, és még kettő. A *Naptárrendszer* egy másik naptárban mutatja a
hónapot, például a héber, az iszlám vagy a perzsa naptárban. A *Naptárnézet* határozza meg, mi látszik belőle a
Gergely-naptár szerinti hónap mellett: csak a hónapja; a Gergely-naptár szerinti hónap alatt a nap kiírva benne; a
hónapja, alatta a Gergely-naptár szerinti nap kiírva; vagy a két hónap egymás mellett.

## Karaktertábla

A `Ctrl+B` vagy az *Eszközök > Karaktertábla* megkeres egy karaktert, és beírja oda, ahol a kurzor áll.

![A Karaktertábla párbeszédablak: bal oldalon a blokkok, a Basic Latin karakterei, és a kiválasztott karakter neve és kódjai](shots/character-table.svg)

- A *Keresés* név alapján keres karaktereket, például `arrow` vagy `euro`.
- A bal oldali lista egy karaktercsoportot választ ki, az alatta lévő sor pedig név szerint szűkíti a csoportokat.
- A jobb oldali rács a csoportot mutatja. A kurzor alatti karakter leírása alul látható.
- A *Beszúrás* beírja a karaktert, a *Másolás* pedig a vágólapra teszi.

Egyszerű ASCII karakterekre állított terminálon a tábla a DOS Navigator *ASCII-táblázat* ablaka: 256 karakter, a
kurzor alatti karakter kódjával decimálisan és hexadecimálisan.

## SmartPad

Az `Alt+Q` vagy a `≡` menü *SmartPad* pontja egy jegyzettömböt nyit meg, amely megmarad egyik munkamenetről a
másikra. Minden megnyitáskor a végére egy sort fűz a dátummal és az idővel, és alá teszi a kurzort, így a jegyzettömb
naplóként olvasható. Ez egy [szerkesztőablak](editor.md), és bezáráskor menti magát.

## A rendszermenü

A menüsor bal szélén lévő `≡` menü azt tartalmazza, ami a Navigator egészéhez tartozik.

| Menüpont | Mit csinál |
|---|---|
| *Névjegy* | Megmutatja a verziót, a licencet és a szerzőt |
| *Parancspaletta* | Bármelyik [parancsot](windows.md#parancspaletta) megtalálja néhány betűje alapján |
| *Képernyő frissítése* | Újrarajzolja az egész képernyőt, felülírva, amit egy másik program hagyott rajta |
| *Képernyő pihentetése* | Azonnal elindítja a képernyővédőt |
| *Képernyőkivágás*, `Shift+Alt+Ins` | A képernyő egy téglalapját a vágólapra másolja |
| *Felhasználói képernyő*, `Alt+F5` | Megmutatja a [konzolt](console.md#a-konzol), amíg le nem nyom egy billentyűt |
| *Kimeneti ablak*, `Ctrl+O` | Félreteszi az ablakokat, hogy a konzolon gépelhessen, majd visszahozza őket |
| *SmartPad*, `Alt+Q` | Megnyitja a [jegyzettömböt](#smartpad) |
| *Kuka be/ki* | Megmutatja vagy elrejti a kukát, amelyre fájlokat húzva törölheti őket |
| *Játékok > Tetris és Pentix*, `Alt+F9` | Megnyitja [a játékot](game.md) |

Az `Alt+X` kilép a Navigatorból. Előbb rákérdez; a kérdésben a *Ne kérdezze újra*, vagy a
[Megerősítések](settings.md#megerősítések) oldalon a *Kilépés megerősítése* kikapcsolja a kérdést.
