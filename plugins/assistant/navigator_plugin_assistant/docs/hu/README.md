# Asszisztens

Az assistant bővítmény a Claude-ot, az Anthropic MI-modelljét kéri meg, hogy magyarázzon el fájlokat, írjon
shellparancsot ahhoz, amit leír, és írjon commitüzeneteket. Csak akkor küld bármit, ha kiválasztja valamelyik
parancsát, és egy munkamenet első kérése előtt megmondja, mit küld.

Szüksége van egy Anthropic API-kulcsra a Claude Console-ból (`console.anthropic.com`). Állítsa be a
`Beállítások > Paraméterek > Asszisztens` alatt az *API-kulcs...* gombbal, vagy az `ANTHROPIC_API_KEY`
környezeti változóban. Ha az Anthropic parancssori eszköze be van jelentkezve (`ant auth login`), az lesz használva,
amikor nincs kulcs beállítva. A kérések a kulcs fiókjára számlázódnak.

## Parancsok

| Parancs | Hol | Mit csinál |
|---|---|---|
| *A fájl magyarázata* | `Eszközök > Bővítmények > Asszisztens`, egy fájl jobb gombos menüje (a *Bővítmények* alatt) | Elküldi a kurzor alatti fájlt, és megnyitja Claude magyarázatát a megjelenítőben: mi a fájl, hogyan épül fel, mi tűnik ki belőle |
| *A fájl összefoglalása* | Ugyanott | A fájl lényege néhány mondatban és a fő pontjai |
| *Parancs leírásból...* | `Eszközök > Bővítmények > Asszisztens` | Megkérdezi, mit tegyen a parancs, és a Claude által írt parancsot a parancssorba teszi, egy megjegyzéssel arról, hogy mit csinál. **Nem fut le**: olvassa el, ha kell, módosítsa, és nyomja meg saját maga az `Enter` billentyűt |
| *Üzenet javaslása (Asszisztens)...* | A git bővítmény Commit ablakának `Git` menüje | Elküldi az előkészített változásokat (`git diff --cached`), és a Claude által írt üzenetet az üzenetsorba teszi. Commitolás előtt szerkessze |

A *Magyarázat* és az *Összefoglalás* válaszai Markdown-oldalak, a Navigator gyorsítótár-könyvtárában tárolva, így a
`Fájlmegtekintési előzmények` menüpontból újra megnyithatók.

## Mit küld el

- *Magyarázat* és *Összefoglalás*: a fájl neve és szövege. A beállításokban megadott korlátnál (kezdetben 256 KiB)
  nagyobb fájlnál kérdés jön: elküldheti az első részét, vagy semmit. Bináris fájlok nem kerülnek elküldésre.
- *Parancs leírásból*: amit begépelt, az aktív panel könyvtárának elérési útja, a shellje és az operációs rendszere
  neve. Fájlnevek és fájltartalmak nem.
- *Üzenet javaslása*: az előkészített változások, ugyanaddig a korlátig.

Minden Navigator-munkamenet első kérése küldés előtt rákérdez, megnevezve, mi megy el és melyik modell kapja. Semmi
sem megy el, amikor a Navigator elindul, amikor egy könyvtár listázódik, vagy amikor megtekint egy fájlt.

Ha a modell megtagadja a választ, erről értesítést kap. Opus és Sonnet esetén a kérés az Anthropic kiszolgálóoldali
tartalékmegoldását is magában foglalja: ha az egyik modell biztonsági okból megtagadja a választ, egy másik, az
Anthropic által választott modell válaszol helyette, ugyanazon a kérésen belül.

## Beállítások

`Beállítások > Paraméterek > Asszisztens`:

| Beállítás | Mit csinál |
|---|---|
| *Modell* | Claude Opus 5.5 (a legképesebb, kezdetben ez), Sonnet 5.5 (gyorsabb, fele áron) vagy Haiku 5.5 (a leggyorsabb és legolcsóbb) |
| *Ráfordítás* | Mennyit gondolkodik a modell, mielőtt válaszol. Kezdetben *Közepes*; a *Magas* lassabb és többe kerül, az *Alacsony* gyorsabb |
| *Fájlból elküldött legfeljebb* | A korlát KiB-ban, amely fölött egy fájlnál kérdés jön |
| *Kérdés a munkamenet első kérése előtt* | Kikapcsolva nincs kérdés, hacsak egy fájl nem túl nagy |
| *API-kulcs...* | Beállítja a kulcsot, amelyet az asztal kulcstartójában tárol, ha a *Mentés a kulcstartóba* be van jelölve, különben a `navigator.ini` fájlban, egyszerű szövegként. Üres kulcs eltávolítja. A mellette lévő sor megmondja, honnan származik a használt kulcs |
