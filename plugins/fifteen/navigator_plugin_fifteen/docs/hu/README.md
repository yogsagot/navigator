# Tizenötös kirakó

A tologatós kirakó: számozott lapkák egy négyzetben egyetlen üres hellyel, amelyeket vissza kell tolni a helyes
sorrendbe, az 1-est a bal felső sarokba, az üres helyet a jobb alsóba. Válassza a `≡ > Játékok > Tizenötös kirakó`
menüpontot.

## Játék

- Egy nyílbillentyű az üres hely melletti lapkát tolja be az üres helyre: a `Left` balra tolja az üres helytől jobbra
  lévő lapkát.
- Ha az üres hely sorában vagy oszlopában bármelyik lapkára kattint, az a lapka és a közte és az üres hely közötti
  lapkák egy-egy hellyel elcsúsznak.
- A már a helyén lévő lapka más színnel jelenik meg.

A lépések száma és az idő a tábla fölött látható. Az óra az első lépéssel indul, és megáll, amíg Ön egy másik
ablakban van. Minden keverés megoldható.

| Billentyű | Mit csinál |
|---|---|
| `F2` | Új játék |
| `F4` | A legjobb eredmények |
| `F5` | Beállítások |
| `Esc` | Bezárja az ablakot |

Ugyanezek megtalálhatók az ablak *Játék* menüjében és a jobb gombos menüjében is.

## Legjobb eredmények

Minden táblamérethez a tíz legjobb játék marad meg: elöl a legkevesebb lépés, mellette az idő. Ha egy játék elég jó
a listához, a nevét kéri.

## Beállítások

A tábla mérete: 3 × 3 (nyolc lapka), 4 × 4 (a klasszikus tizenötös), 5 × 5 vagy 6 × 6. Az OK új játékot kezd ezzel
a mérettel. A `navigator.ini` fájlban, a `[plugin_fifteen]` alatt `size` néven tárolódik.
