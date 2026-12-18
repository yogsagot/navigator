# Sudoku

Izpolnite mrežo tako, da vsaka vrstica, vsak stolpec in vsak kvadrat 3 × 3 vsebuje števke od 1 do 9, vsako enkrat.
Izberite `≡ > Igre > Sudoku`. Vsaka uganka je narejena na novo in ima natanko eno rešitev.

## Igranje

| Tipka | Kaj naredi |
|---|---|
| Puščice | Premikajo kazalec (čez rob naokrog na drugo stran) |
| `1`–`9` | Vpiše števko; ista števka še enkrat jo izbriše |
| `Del`, `Backspace`, `0` | Izprazni polje |
| `Ins`, `P` | Svinčnik vklopljen ali izklopljen: števke so tedaj opombe |
| `Alt+1`–`Alt+9` | Opomba, v katerem koli načinu |
| `F3` | Nasvet |
| `F6` | Preveri |
| `Ctrl+Z`, `Alt+Backspace` / `Ctrl+Y` | Razveljavi / Uveljavi |
| `F2` | Nova uganka |
| `F4` | Rekordi |
| `F5` | Nastavitve igre |
| `Esc` | Zapre okno |

Klik izbere polje. Števke same uganke so krepke in jih ni mogoče spremeniti. Števka, ki se v svoji vrstici, stolpcu
ali kvadratu ujema z drugo, je prikazana rdeče, in vsako polje s števko pod kazalcem je označeno.

**Opombe**: majhne števke v polju (prikazane so največ tri; vrstica pod mrežo navede vse opombe polja pod kazalcem).
Vpis števke jo odstrani iz opomb naokrog.

**Nasvet** izpolni eno polje in pove, zakaj: to je edina števka, ki sodi vanj, ali edino preostalo mesto za števko v
njeni vrstici, stolpcu ali kvadratu. **Preveri** označi napačno vpisana polja, do vaše naslednje poteze.

## Vrnitev k uganki

Zaprite okno ali končajte Navigator z nedokončano uganko in ko naslednjič odprete Sudoku, se vrne takšna, kot ste jo
pustili (z opombami, časom in vsem). `F2` namesto tega začne novo.

## Rekordi

Za vsako težavnost se hrani deset najboljših časov. Uganka, rešena z nasvetom, se ne uvrsti.

## Nastavitve igre

| Težavnost | Kaj zahteva rešitev |
|---|---|
| Lahka | Samo polja, v katera sodi ena sama števka; podanih vsaj 36 števk |
| Srednja | Tudi števke z enim samim preostalim mestom v vrstici, stolpcu ali kvadratu |
| Težka | Več kot to: pari, verige ali preizkušanje števke |

OK naredi novo uganko. Hrani se v `navigator.ini` kot `difficulty` pod `[plugin_sudoku]`.
