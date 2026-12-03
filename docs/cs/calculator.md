# Kalkulačka

`Ctrl+F6` nebo *Nástroje > Kalkulačka* otevře kalkulačku. Na řádek napíšete výraz a jeho hodnota se počítá už
během psaní. `Enter` výraz vyhodnotí: výraz se uloží do historie řádku a hodnota zůstane vybraná, takže číslice
začne nový výpočet a operátor pokračuje od hodnoty.

![Jednoduchá podoba kalkulačky s výrazem na řádku a hodnotou pod ním](shots/calculator.svg)

## Čtyři podoby

Kalkulačka má čtyři podoby, které se volí v pruhu podél jejího horního okraje, v nabídce *Kalkulačka*, nebo
dalším stiskem `Ctrl+F6`, který přejde na následující. Kalkulačka si pamatuje podobu, kterou jste použili
naposledy.

- *Jednoduchá* je kapesní kalkulačka: číslice a čtyři základní operace.
- *Klasická* ukazuje hodnotu najednou v pěti tvarech: desítkově, šestnáctkově, dvojkově, osmičkově a ve vědeckém
  zápisu.
- *Vědecká* přidává funkce, volbu úhlové jednotky, paměť a poslední výsledek.
- *Programátorská* pracuje s celými čísly zvolené velikosti ve čtyřech soustavách.

V podobách *Jednoduchá*, *Vědecká* a *Programátorská* píše do řádku klávesnice pod ním, stejně jako skutečná
klávesnice. Funkční klávesa obalí číslo před kurzorem: `9` a potom `√` dá `SQRT(9)`.

## Výrazy

| Napíšete | Co to je |
|---|---|
| `12`, `1.5`, `.5`, `1E+3` | Čísla |
| `$FF`, `0FFh`, `0x1F` | Šestnáctková čísla |
| `101b`, `0b101` | Dvojková čísla |
| `17o` | Osmičkové číslo |
| `+`, `-`, `*`, `/` | Čtyři základní operace |
| `^` | Mocnina: `2^10` |
| `%` | Zbytek po dělení dvou celých čísel |
| `&`, `\|`, `\`, `~` | Bitové and, or, exclusive or a not |
| `<<`, `>>` | Posuny |
| `=`, `<>`, `<`, `>`, `<=`, `>=` | Porovnání, která dávají 1 nebo 0 |
| `&&`, `\|\|` | And a or dvou pravdivostních hodnot |
| `(`, `)` | Závorky |
| `PI` | Číslo π |

Velká a malá písmena se nerozlišují. Násobení a dělení mají přednost před sčítáním a odčítáním a mocnina před
nimi všemi.

Funkce jsou `SIN`, `COS`, `TAN`, `CTAN`, `ARCTAN`, `SQR` (druhá mocnina), `SQRT` (druhá odmocnina), `LN`, `LG`
(logaritmus o základu deset), `EXP`, `SIGN` a `IF(condition, a, b)`, které má hodnotu `a`, když je podmínka
pravdivá, a jinak `b`.

## Klasická

![Klasická podoba: výraz 2*(3+4) a jeho hodnota 14 desítkově, šestnáctkově, dvojkově, osmičkově a v exponentovém tvaru, přičemž Kopie jako volí, který tvar se zkopíruje](shots/calculator-classic.svg)

Pět řádků ukazuje hodnotu v každém tvaru; u čísla, které není celé, se šestnáctkově, dvojkově a osmičkově
zobrazí jeho celá část.

- *Vyhodnotit* výraz spočítá, stejně jako `Enter`.
- *Kopie jako* volí tvar a *Kopírovat* vloží hodnotu v tomto tvaru do schránky.
- *Zavřít* kalkulačku zavře.

## Vědecká

![Vědecká podoba: sqrt(2)*sin(45) spočítané ve stupních jako 1, s volbami Stupně, Radiány a Grady a klávesnicí funkcí](shots/calculator-scientific.svg)

- *Stupně*, *Radiány* a *Grady* volí jednotku, kterou goniometrické funkce přijímají a vracejí.
- Další funkce: `ASIN`, `ACOS`, `ATAN`, `SINH`, `COSH`, `TANH`, `ABS`, `CBRT`, `ROOT(x, n)`, `LOG`, `LOG2`,
  `FACT` a `!` za číslem pro jeho faktoriál. `E` je číslo e.
- `ANS` nebo klávesa *Ans* je poslední vyhodnocená hodnota.
- Paměťové klávesy: *MS* hodnotu uloží, *MR* ji vyvolá, *M+* a *M−* k ní přičtou a od ní odečtou a *MC* ji
  vymaže.
- *2nd* a *hyp* mění, co funkční klávesy píší: inverzní funkce a hyperbolické funkce.

## Programátorská

![Programátorská podoba: 255*3+1 zobrazené jako 2FE, 766, 1 376 a 10 1111 1110 ve čtyřech soustavách, velikost slova, Se znaménkem a klávesnice šestnáctkových číslic a bitových operací](shots/calculator-programming.svg)

- *HEX*, *DEC*, *OCT* a *BIN* volí soustavu, ve které čísla píšete. Hodnota se zobrazuje ve všech čtyřech.
- *QWORD*, *DWORD*, *WORD* a *BYTE* volí velikost čísla: 64, 32, 16 nebo 8 bitů. Výsledek, který se nevejde, se
  ořízne na tuto velikost.
- *Se znaménkem* čte číslo jako číslo se znaménkem. Když není zaškrtnuto, číslo není nikdy záporné.
- Dělení dává celé číslo.
- Operace lze zapsat i slovy: `AND`, `OR`, `XOR`, `NAND`, `NOR`, `NOT`, `MOD`, `SHL`, `SHR`, `SAR`, `ROL`
  a `ROR`.
- *Bitová klávesnice* v nabídce *Kalkulačka* zobrazí místo kláves 64 bitů. Kliknutí nebo `Space` bit přepne.

## Klávesy

| Klávesa | Co dělá |
|---|---|
| `Enter` | Vyhodnotí výraz |
| `Ctrl+F6` | Další podoba |
| `Ctrl+1` až `Ctrl+4` | Jednoduchá, Klasická, Vědecká, Programátorská, pokud terminál tyto klávesy posílá |
| `Down` na řádku | Historie výrazů |
| `Esc` | Zavře kalkulačku |
