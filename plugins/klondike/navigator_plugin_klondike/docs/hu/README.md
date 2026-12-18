# Klondike pasziánsz

Türelemjáték egy játékosnak. Válassza a `≡ > Játékok > Klondike pasziánsz` menüpontot.

## A szabályok

A paklit hét oszlopba osztjuk ki, mindegyik utolsó lapja képpel felfelé fekszik; a maradék a talon, bal fent. Mind
az 52 lapot fel kell juttatni a négy alapra, jobb fent: mindegyik ásszal kezdődik, és egy színben épül felfelé a
királyig.

- Az oszlopokban egy lap egy eggyel magasabb, ellenkező színű lapra kerül (piros 7-es fekete 8-asra). Az így épített
  sor együtt mozog.
- Üres oszlopba csak király tehető (azzal együtt, ami rá van építve).
- Ha egy oszlop felfordított lapjait elviszik, az alattuk lévő lap felfordul.
- A talon a mellette lévő dobópaklira oszt, egyesével vagy hármasával (lásd Beállítások); a dobópaklinak csak a
  legfelső lapja játszható ki. Ha a talon kiürül, visszaveszi a dobópaklit, és újra oszt.

## Játék

Egérrel: kattintson egy lapra, hogy felvegye a rajta lévő lapokkal együtt; kattintson egy kupacra, hogy oda tegye
őket. A talonra kattintás húz. A dupla kattintás a lapot a saját alapjára küldi.

| Billentyű | Mit csinál |
|---|---|
| `Left`, `Right` | Kupacról kupacra viszi a kurzort |
| `1`–`7` | Az adott oszlopra ugrik |
| `Up`, `Down` | Egy oszlopban a felveendő lap (és vele az alatta lévők) |
| `Enter` | Felvesz, vagy leteszi a kurzor alatti kupacra |
| `Esc` | Visszateszi, amit felvett (ha nincs felvéve semmi: bezárja az ablakot) |
| `Space` | Húz a talonból |
| `F`, `Ins` | A kurzor alatti lapot a saját alapjára küldi |
| `Ctrl+Z`, `Alt+Backspace` | Visszavonás |
| `F3` | Maradék le: ha már minden lap fel van fordítva, minden, ami maradt, magától felmegy |
| `F2` | Új osztás |
| `F4` | Az eredmények |
| `F5` | Beállítások |

Amit felvett, sárgán látszik. Egy oszlop lefordított lapjai egyetlen lapba vannak összecsukva, rajta a számukkal. A
lépések száma és az idő az asztal fölött látható; az óra az első lépésével indul, és megáll, amíg Ön egy másik
ablakban van.

## Eredmények

Mindkét húzási módhoz: a lejátszott és a megnyert osztások, a leggyorsabb győzelem és a legkevesebb lépésből álló
győzelem. Egy osztás akkor számít lejátszottnak, amikor már lépett benne.

## Beállítások

Egyesével húzni a lapokat, vagy hármasával (nehezebb). Az OK újra oszt. A `navigator.ini` fájlban, a
`[plugin_klondike]` alatt `draw` néven tárolódik.
