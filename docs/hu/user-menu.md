# A felhasználói menü és a fájltársítások

## A felhasználói menü

Az `F2` a saját parancsait tartalmazó menüt nyitja meg. A Navigator egy `.navigator-menu.ini` nevű fájlt keres a
panel könyvtárában és minden fölötte lévő könyvtárban; ez a *helyi* menü. Ha nincs ilyen, a *globális* menüt
használja, a Navigator konfigurációs könyvtárában lévő `menu.ini` fájlt.

![A Navigatorral szállított felhasználói menü: négy parancs és öt almenü](shots/user-menu.svg)

A menüben az `F2` vált a helyi és a globális menü között, az `F4` pedig a szerkesztőben nyitja meg a látható menüt.
A *Beállítások > Globális menü megadása* és a *Helyi menü megadása* szintén ezeket szerkeszti.

### Menü írása

```ini
# A comment
~S~how the file = less !.!

[Archive]
~P~ack this file = tar czf !.tar.gz !.!
-
~L~ist = tar tf !.!
```

- A `Caption = command` egy menüpont. Az alatta lévő behúzott sorok ugyanannak a menüpontnak további parancsai.
- A `[Name]` almenüt kezd, a `[Name/Inner]` pedig egy azon belüli almenüt.
- Az egyetlen `-` jelet tartalmazó sor elválasztó.
- A betű elé írt `~` a menüpont gyorsbillentyűjévé teszi a betűt. Az `F1`–`F12` egyikével és egy szóközzel kezdődő
  feliratú menüpont azzal a billentyűvel választható ki.

Ezek az aktív panel kurzora alatti fájlt jelölik:

| Amit ír | Amivé válik |
|---|---|
| `!` | A név a kiterjesztése nélkül |
| `.!` | A kiterjesztés, a pontjával együtt |
| `!.!` | A teljes név |
| `!\` | A könyvtár, `/` jellel a végén |
| `!/` | A könyvtár, a záró `/` nélkül |
| `!!` | Egy `!` jel |

Ugyanezek `!` helyett `$` jellel a másik panel fájlját jelölik, ezért egy saját `$` jelhez írjon `$$`-t. A `%1` egy
fájl, amely az aktív panel jelölt neveit sorolja fel, a `%2` pedig a másik panelét.

A `%3`–`%9` olyan szavak, amelyeket a menüpont futtatásakor a Navigator megkérdez. Egy `<Title` sor címet ad a
kérdésnek, a `<=text` pedig kiinduló választ ír be.

A neveket a Navigator idézőjelezi a parancsértelmező számára, ahol szükséges, ezért ne tegyen köréjük idézőjelet. A
parancsok a konzol parancsértelmezőjében futnak, mintha Ön gépelte volna be őket.

## Fájltársítások

A konfigurációs könyvtárban további öt fájl határozza meg, hogyan kezelődik az egyes fájlfajták. Mindegyikben
fájlmaszkonként egy szakasz van.

| Fájl | Mit határoz meg | Honnan szerkeszthető |
|---|---|---|
| `extensions.ini` | Mit futtat az `Enter` egy fájlon | *Beállítások > Kiterjesztésfájl szerkesztése* |
| `viewers.ini` | Mit futtat az `F3` a megjelenítő helyett | *Beállítások > Megjelenítők* |
| `editors.ini` | Mit futtat az `F4` a szerkesztő helyett | *Beállítások > Szerkesztők* |
| `quickrun.ini` | Mit futtat a `Ctrl+Shift+F1`–`Ctrl+Shift+F10` | *Beállítások > Quick run fájl szerkesztése* |
| `highlight.ini` | Hogyan színezi a szerkesztő és a megjelenítő a fájlt, és a szerkesztő beállításai hozzá | *Beállítások > Kiemelésfájl szerkesztése* |

Az `Alt+F3` mindig a Navigator saját megjelenítőjét használja. Az `Alt+F4` az `editors.ini` programját használja,
míg az `F4` a Navigator szerkesztőjét, és fordítva; lásd [a szerkesztőt](editor.md#fájl-megnyitása). Mindegyik fájl
példákkal íródik ki a Navigator első indításakor. A `highlight.ini` leírása a [Szintaxiskiemelés](editor.md#szintaxiskiemelés)
részben található.
