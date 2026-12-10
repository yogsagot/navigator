# Projektek

![Egy projekt: bal oldalon a mappa fája, két fájl lapokon, és a második szövege](shots/project.svg)

A *Fájl > Projektek > Megnyitás* egy mappát választ ki egy [fából](../trees.md#könyvtárváltás), és projektként nyitja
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
