# Aknakereső

Az aknamezős játék: a pálya néhány mezője aknát rejt. Nyisson fel minden mezőt, amely nem akna; a felnyitott mező
megmutatja, hány akna érintkezik vele. Ha aknát nyit fel, elveszíti a játékot. Válassza a
`≡ > Játékok > Aknakereső` menüpontot.

## Játék

Az első mező soha nem akna, és felnyit egy területet, ahonnan elindulhat. Az a mező, amely körül nincs akna, a
szomszédait is felnyitja. Jelölje zászlóval azt a mezőt, amelyben biztos; a pálya fölötti számláló a maradék aknák
számát mutatja, levonva belőle a zászlóit.

| Egér | Mit csinál |
|---|---|
| Bal gomb | Felnyitja a mezőt. Olyan felnyitott számon, amelynek minden zászlaja a helyén van, felnyitja az összes többi mezőt körülötte |
| Jobb gomb | Zászlót tesz a mezőre; újra, kérdőjelet (lásd Beállítások); újra, semmit |
| Középső gomb | Felnyit egy felnyitott szám körül, ahogy rajta a bal gomb teszi |

| Billentyű | Mit csinál |
|---|---|
| Nyilak, `Home`, `End`, `PgUp`, `PgDn` | Mozgatják a kurzort |
| `Space`, `Enter` | Felnyitja a mezőt, vagy egy felnyitott szám körül |
| `F`, `Ins` | Zászló, kérdőjel, semmi |
| `F2` | Új játék |
| `F4` | A legjobb idők |
| `F5` | Beállítások |
| `Esc` | Bezárja az ablakot |

Az óra az első mezővel indul, és megáll, amíg Ön egy másik ablakban van.

## Legjobb idők

Minden pályához a tíz legjobb idő marad meg. Ha egy idő elég jó a listához, a nevét kéri.

## Beállítások

| Beállítás | Mit csinál |
|---|---|
| Pálya | Kezdő (9 × 9, 10 akna), Haladó (16 × 16, 40 akna), Szakértő (30 × 16, 99 akna) vagy Egyéni |
| Szélesség, Magasság, Aknák | Az egyéni pálya: 5–30 széles, 5–16 magas, legalább egy akna és egy szabad mező |
| Kérdőjelek | Egy zászlóra adott második jobb kattintás kérdőjelet tesz; kikapcsolva törli a zászlót |

Az OK új játékot kezd. A `navigator.ini` fájlban, a `[plugin_mines]` alatt tárolódnak.
