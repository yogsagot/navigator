# Klondike-kabale

Kabalen for én spiller. Vælg `≡ > Spil > Klondike-kabale`.

## Reglerne

Kortspillet lægges ud i syv kolonner, det sidste kort i hver vendt op; resten er talonen, øverst til venstre. Flyt
alle 52 kort op på de fire grundbunker øverst til højre: hver begynder med et es og bygges op i én kulør til kongen.

- I kolonnerne lægges et kort på et, der er én højere, i den anden farve (en rød 7 på en sort 8). En række, der er
  bygget på den måde, flyttes samlet.
- En tom kolonne tager kun en konge (med det, der er bygget på den).
- Når en kolonnes opvendte kort flyttes væk, vendes kortet under dem op.
- Talonen giver ud til kastebunken ved siden af, ét kort ad gangen eller tre (se Opsæt); kun kastebunkens øverste kort
  kan spilles. Når talonen er tom, tager den kastebunken tilbage og giver igen.

## Sådan spiller du

Med musen: klik på et kort for at tage det op sammen med kortene på det; klik på en bunke for at lægge dem der. Et
klik på talonen trækker. Et dobbeltklik sender et kort til dets grundbunke.

| Tast | Hvad den gør |
|---|---|
| `Left`, `Right` | Flyt markøren fra bunke til bunke |
| `1`–`7` | Gå til den kolonne |
| `Up`, `Down` | I en kolonne: kortet, der skal tages op (og med det dem under det) |
| `Enter` | Tag op, eller læg ned på markørens bunke |
| `Esc` | Læg det, du har taget op, tilbage (er intet taget op: luk vinduet) |
| `Space` | Træk fra talonen |
| `F`, `Ins` | Send markørens kort til dets grundbunke |
| `Ctrl+Z`, `Alt+Backspace` | Fortryd |
| `F3` | Læg resten op: når alle kort er vendt op, går resten op af sig selv |
| `F2` | Ny omgang |
| `F4` | Resultater |
| `F5` | Opsæt |

Det, du har taget op, vises med gult. En kolonnes nedvendte kort er foldet sammen til ét kort med deres antal på. Træk
og tid vises over bordet; uret starter ved dit første træk og står stille, mens du er i et andet vindue.

## Resultater

For hver måde at trække på: de spillede og de vundne omgange, den hurtigste sejr og sejren med færrest træk. En omgang
tæller som spillet, så snart du har gjort et træk i den.

## Opsæt

Træk ét kort ad gangen eller tre kort ad gangen (sværere). OK giver igen. Det gemmes i `navigator.ini` som `draw` under
`[plugin_klondike]`.
