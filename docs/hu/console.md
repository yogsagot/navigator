# A parancssor és a konzol

A panelek alatt egy parancssor van, az ablakok mögött pedig egy konzol: egy terminál, amelyben a parancsértelmező
(shell) fut.

## A parancssor

Amit akkor gépel, amikor egy panelnél van a billentyűzet, az a parancssorba kerül. Az `Enter` lefuttatja a
parancsértelmezőben, az aktív panel könyvtárában, és a kimenet a konzolon jelenik meg.

![A parancssor a begépelt 'cat s' szöveggel és a két névvel, amelyek kiegészítik](shots/completion.svg)

| Billentyű | Mit csinál |
|---|---|
| `Enter` | A parancs futtatása |
| `Ctrl+Enter` | A kurzor alatti fájl nevének beírása a sorba |
| `Ctrl+E`, `Ctrl+X` | Az előző és a következő parancs visszahívása |
| `Tab` | A gépelt szó kiegészítése, ha a sorban van szöveg |
| `Esc` | A sor törlése |

Amíg a sorban szöveg van, a `Left`, `Right`, `Home` és `End` billentyűk azt szerkesztik. Egy panelen lévő programon
az `Enter` lefuttatja a programot.

Egy parancs után a panelek újraolvassák a könyvtárukat, és ha a parancs könyvtárat váltott, az aktív panel követi a
parancsértelmezőt.

## A konzol

A `Ctrl+O` elrejti az ablakokat és megmutatja a konzolt; a `Ctrl+O` ismét visszahozza őket. Amíg az ablakok el
vannak rejtve, a billentyűk a parancsértelmezőhöz kerülnek, vagy a benne futó programhoz.

![A konzol: két, a parancsértelmező promptjánál begépelt parancs, az ls -l és a git status --short, a kimenetükkel, alul a parancssorral](shots/console.svg)

A `Shift+PgUp` és a `Shift+PgDn` visszagörget abban, amit a konzol korábban mutatott, a `Shift+Up` és a
`Shift+Down` pedig soronként görget.

Amíg egy program fut a konzolon, minden billentyűt megkap, az `F1`-et és az `F10`-et is; előbb lépjen ki a
programból a maga módján.

## Parancs ablakban

Egy parancs a konzol helyett saját ablakban is futhat, a panelek mellett. Kezdje a parancssort `&` jellel, vagy az
`Enter` helyett nyomja meg a `Shift+Enter` billentyűt.

![Távoli héj egy ssh backup@files.example.org című ablakban: a kiszolgáló üdvözlése és egy df parancs a kimenetével](shots/command-window.svg)

Az ablakban futó program minden billentyűt megkap, kivéve azokat, amelyek egy másik ablakot hoznak előre. Amikor
véget ér, az ablak megtartja a kimenetét, és a címe megmutatja, hogyan ért véget; az `Esc` vagy az `Enter` bezárja.
Ha az ablakot a program futása közben zárja be, a program leáll.

Az *Eszközök > Távoli héj* egy ilyen ablakban nyit parancsértelmezőt egy kiszolgálón, egy konténerben vagy egy
eszközön.

## Parancs futtatása

A *Fájl > OS-parancs futtatása* egy parancsot kér egy olyan sorban, amely a parancssorral közös előzményeket
használ.

- Az *Ablakban* saját ablakban futtatja, nem a konzolon.
- A *Nagyítva* az egész asztalra kiterjedően nyitja meg az ablakot.
- A *Modális* az ablakban tartja a billentyűzetet, amíg be nem zárják.

## Parancselőzmények

Az `Alt+F8` vagy az *Eszközök > Parancselőzmények* felsorolja a begépelt parancsokat, a legújabbat a végén.

![A Parancselőzmények párbeszédablak: hat parancs, az első megtartottként jelölve, valamint a Futtatás, Beszúrás, Szerk., Törlés és Mégse gomb](shots/command-history.svg)

- A *Futtatás* vagy az `Enter` lefuttatja a kurzor alatti parancsot.
- A *Beszúrás* futtatás nélkül a parancssorba teszi.
- A *Szerk.* egy párbeszédablakban módosítja; a módosított parancs lesz a legújabb.
- A *Törlés* vagy a `Del` eltávolítja az előzményekből.

A listán való gépelés a fölötte lévő *Szűrő* sorba kerül, és a lista csak azokat a parancsokat mutatja, amelyek tartalmazzák a szöveget, kis- és nagybetűtől függetlenül; az `Esc` törli, és a mellette lévő *X* is.

Az *Eszközök > Közelítő keresés az előzményekben*, `Alt+Shift+F8`, az itt és a parancsértelmezőben begépelt
parancsok között keres az `fzf` segítségével.

## Fájlelőzmények

Az `Alt+PgDn` a korábban megtekintett, az `Alt+PgUp` a korábban szerkesztett fájlokat sorolja fel; az *Eszközök*
menüben ezek a *Fájlmegtekintési előzmények* és a *Fájlszerkesztési előzmények*. A *Megnyitás* újra megnyitja a
kurzor alatti fájlt, a *Törlés* pedig eltávolítja a listából.
