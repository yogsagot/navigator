# Git

A git bővítmény elhozza a gitet a Navigatorba: minden fájl állapotát és az ágat a panelekben, valamint a PyCharm
git-eszközeit -- egy tároló előzményeit az ágaival, egy ablakot a változások előkészítéséhez és commitolásához, és az
ágak párbeszédablakát. Azzal a tárolóval dolgozik, amelyben az aktív panel van, és maga futtatja a `git` parancsot,
így csak telepített gitre van szüksége.

| Parancs | Billentyű | Mit nyit meg |
|---|---|---|
| `Eszközök > Bővítmények > Git > Napló` | `Ctrl+Shift+G` | [A napló](#a-napló) |
| `Eszközök > Bővítmények > Git > Commit...` | `Alt+Shift+G` | [A Commit ablak](#a-commit-ablak) |
| `Eszközök > Bővítmények > Git > Ágak...` | `Ctrl+Shift+B` | [Ágak](#ágak) |

Az a billentyű, amelyet már egy másik bővítmény vagy az Ön saját billentyűkiosztása használ, szabadon marad; a
`Beállítások > Konfiguráció > Billentyűkiosztás` az ablakok billentyűit a *Git-napló* és a *Git-commit* alatt
sorolja fel. Tárolón kívül a parancsok szürkék, és a menü megmondja, miért. Egy panelben a fájl helyi menüjében (a
*Bővítmények* alatt) található a *Git: a fájl előzményei* pont, amely csak annak a fájlnak a naplóját nyitja meg.

## A napló

Bal oldalon vannak az ágak: *Minden ág*, a kivett ág (*HEAD*), a helyi ágak, a távoli ágak távoli tárolónként, és a
címkék. Az `Enter` egy ágon megmutatja annak előzményeit.

Jobb oldalon vannak a commitok, a legújabb elöl, mindegyik a commitgráffal, a rá mutató ágakkal és címkékkel, a
tárgyával, szerzőjével, dátumával és rövid hash-ével. A gépelés a fölöttük lévő *Szűrő* sorba kerül, amely azokat a
commitokat tartja meg, amelyek tárgya, szerzője vagy hash-e minden begépelt szót tartalmaz. A napló annyi commitot olvas
be, amennyit a `Beállítások > Paraméterek > Git` megad (kezdetben 1000-et).

A commitok alatt látható a kurzor alatti commit (a hash-e, szerzője, dátuma és teljes üzenete) és az általa módosított
fájlok. Az `Enter` vagy az `F3` egy fájlon a fájlt a commit előtti változata mellett mutatja meg.

| Billentyű | Mit csinál |
|---|---|
| `Tab`, `Shift+Tab` | Váltás az ágak, a commitok és a fájlok között |
| `Enter` | Ágon az ág előzményei; commiton ugrás a fájljaira; fájlon a változásai |
| `F3` | A kurzor alatti fájl a commit előtti változata mellett |
| `Ctrl+A` | Minden ág előzményei |
| `Ctrl+R` | A tároló újraolvasása |
| `Esc` | Az ablak bezárása |

## A Commit ablak

A munkafa változásai az *Ütközések*, *Előkészítve*, *Változások* és *Követetlen* csoportokban, mindegyik fájl azzal a
betűvel, amelyet a panelek is adnak neki: `M` módosult, `A` hozzáadva, `D` törölve, `R` átnevezve, `?` követetlen, `U`
ütközésben. Az a fájl, amely az előkészítettekben és utánuk is változott, kétszer szerepel.

| Billentyű | Mit csinál |
|---|---|
| `Space`, `Ins` | A kurzor alatti fájl előkészítése, vagy visszavétele, ha elő van készítve; egy csoport fejlécén az egész csoporté. Egy ütközésben lévő fájl előkészítése feloldottnak jelöli |
| `Gray +`, `Gray -` | Minden változás előkészítése, minden visszavétele |
| `Enter`, `F3` | A fájl a másik változata mellett: az előkészített fájl a HEAD-beli mellett, a többi az előkészített mellett |
| `F4` | A fájl szerkesztése |
| `Ctrl+Enter` | Commit |
| `Ctrl+R` | A munkafa újraolvasása |

Az üzenetet az *Üzenet* sorba írja, vagy az egészet a Navigator szerkesztőjében az *Üzenet* gombbal: ott mentse el,
és az ablak visszaveszi. Jelölje be a *Módosítás* négyzetet, ha új commit helyett az utolsót akarja módosítani; az üres
üzenetet ilyenkor az utolsó commit üzenete tölti ki. A *Commit* szürke, amíg nincs semmi előkészítve és nincs üzenet.
Az *Elvetés* kérdés után visszavonja a kurzor alatti fájl változásait (vagy a fejlécén egy egész csoportét); a git által
nem követett fájlokhoz nem nyúl.

Az ablak újraolvassa a munkafát, valahányszor a Navigator ment egy fájlt, vagy befejez egy másolást, áthelyezést vagy
törlést.

Más bővítmények további módokat adhatnak az üzenet megírására az ablak *Git* menüjében: az asszisztens bővítmény
*Üzenet javaslása (Asszisztens)* pontja az előkészítettek alapján ír egyet.

## Ágak

Az ágak párbeszédablaka: a címe a kivett ág, utána jön az *Új ág*, a *Váltás címkére vagy revízióra*, a helyi és a
távoli ágak. Egy ág kiválasztása megnyitja, mit lehet vele tenni:

- *Váltás*: átvált rá. Egy távoli ágat új helyi ágként vesz ki, amely azt követi.
- *Új ág innen*: onnan induló ágat hoz létre, és átvált rá.
- *Összefésülés a jelenlegibe*: a kivett ágba fésüli. Ha az összefésülés ütközéseken megáll, egy párbeszédablak jelzi:
  oldja fel őket, készítse elő a fájlokat a Commit ablakban, és commitoljon.
- *Átnevezés*: átnevez egy helyi ágat.
- *Törlés*: kérdés után töröl egy helyi ágat. Azt az ágat, amelynek commitjai egyetlen más ágon sincsenek rajta, csak
  egy második kérdés után törli.

Ha a git megtagad valamit (például a munkafa olyan változásait, amelyeket egy váltás felülírna), a saját üzenete
jelenik meg. Minden változás után a panelek és a bővítmény nyitott ablakai újraolvassák a tárolót.

## Állapot a panelekben

Egy git-munkafában minden fájl és könyvtár, amelyet egy panel listáz, egy betűvel végződik, a `Beállítások > Színek`
*VCS* bejegyzéseinek színeiben:

| Betű | Jelentés |
|---|---|
| `M` | Módosult |
| `A` | Hozzáadva (előkészítve) |
| `D` | Törölve |
| `R` | Átnevezve vagy másolva |
| `?` | Követetlen |
| `!` | Figyelmen kívül hagyva |
| `U` | Nincs összefésülve: feloldandó ütközés |

Egy könyvtár az alatta változott dolgok legerősebb betűjét kapja (`U`, majd `M`, `D`, `R`, `A`, `?`); egy figyelmen
kívül hagyott fájl semmit sem jelez a könyvtáráról. A panel címe megnevezi az ágat, azzal együtt, mennyivel jár előrébb
és mennyivel marad le az upstreamhez képest (`main ↑2↓1`; leválasztott HEAD esetén a commitját mutatja), és a cím
buboréksúgója ugyanezt szavakkal mondja el. Az ág elmarad, mielőtt az elérési út olvashatatlanul rövidre vágódna.

A git minden listázás után, a bővítmény saját szálán olvasódik be, így egy lassú `git status` sosem tartja fel a
panelt. Ha a *Panelek automatikus frissítése* be van kapcsolva (`Beállítások > Fájlkezelő > Beállítás`), a Navigatoron
kívül végzett `git add` vagy `git commit` azonnal látszik. Csak a helyi lemez olvasódik be, sosem egy archívum vagy egy
*Keresés:* lista.

## Beállítások

`Beállítások > Paraméterek > Git`:

| Beállítás | Mit csinál |
|---|---|
| *Egyszerre beolvasott commitok* | Hány commitot olvas be a napló |
| *Commitgráf rajzolása* | A gráf a tárgyak mellett |
| *A napló megnyitása minden ágon* | A napló minden ág előzményeivel indul, különben a kivett ágéval |
| *Git állapot* | Minden fájl betűje és az ág a panelekben ([Állapot a panelekben](#állapot-a-panelekben)) |
