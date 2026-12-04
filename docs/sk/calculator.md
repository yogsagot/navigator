# Kalkulačka

`Ctrl+F6` alebo *Nástroje > Kalkulačka* otvorí kalkulačku. Výraz píšete na riadok a jeho hodnota sa vypočíta počas písania. `Enter` výraz vyhodnotí: výraz sa zapíše do histórie riadka a hodnota zostane vybraná, takže číslica začne nový výpočet a operátor pokračuje od hodnoty.

![Jednoduchá podoba kalkulačky s výrazom na riadku a hodnotou pod ním](shots/calculator.svg)

## Štyri podoby

Kalkulačka má štyri podoby. Vyberiete ich z pásu v jej hornej časti, z ponuky *Kalkulačka* alebo opätovným stlačením `Ctrl+F6`, ktoré prejde na nasledujúcu. Kalkulačka si pamätá podobu, ktorú ste použili naposledy.

- *Jednoduchý* je vreckový kalkulátor: číslice a štyri základné operácie.
- *Klasická* zobrazuje hodnotu naraz v piatich tvaroch: desiatkovom, šestnástkovom, dvojkovom, osmičkovom a vedeckom zápise.
- *Vedecká* pridáva funkcie, voľbu jednotky uhla, pamäť a posledný výsledok.
- *Programátorská* počíta s celými číslami zvolenej veľkosti v štyroch sústavách.

V podobách *Jednoduchý*, *Vedecká* a *Programátorská* klávesy pod riadkom píšu do riadka rovnako ako klávesnica. Kláves funkcie obalí číslo pred kurzorom: `9` a potom `√` dá `SQRT(9)`.

## Výrazy

| Napíšete | Čo to je |
|---|---|
| `12`, `1.5`, `.5`, `1E+3` | Čísla |
| `$FF`, `0FFh`, `0x1F` | Šestnástkové čísla |
| `101b`, `0b101` | Dvojkové čísla |
| `17o` | Osmičkové číslo |
| `+`, `-`, `*`, `/` | Štyri základné operácie |
| `^` | Mocnina: `2^10` |
| `%` | Zvyšok po delení dvoch celých čísel |
| `&`, `\|`, `\`, `~` | Bitové and, or, exclusive or a not |
| `<<`, `>>` | Posuny |
| `=`, `<>`, `<`, `>`, `<=`, `>=` | Porovnania, ktoré dávajú 1 alebo 0 |
| `&&`, `\|\|` | And, or dvoch pravdivostných hodnôt |
| `(`, `)` | Zátvorky |
| `PI` | Číslo π |

Veľké a malé písmená sú rovnocenné. Násobenie a delenie majú prednosť pred sčítaním a odčítaním a mocnina pred všetkým ostatným.

Funkcie sú `SIN`, `COS`, `TAN`, `CTAN`, `ARCTAN`, `SQR` (druhá mocnina), `SQRT` (druhá odmocnina), `LN`, `LG` (logaritmus so základom desať), `EXP`, `SIGN` a `IF(podmienka, a, b)`, ktorá dáva `a`, keď podmienka platí, a inak `b`.

## Klasická

![Klasická podoba: výraz 2*(3+4) a jeho hodnota 14 v desiatkovom, šestnástkovom, dvojkovom, osmičkovom a exponenciálnom tvare, pričom Kópia ako určuje, ktorý sa skopíruje](shots/calculator-classic.svg)

Päť riadkov zobrazuje hodnotu v jednotlivých tvaroch; číslo, ktoré nie je celé, ukazuje v šestnástkovom, dvojkovom a osmičkovom tvare svoju celú časť.

- *Vyhodnotiť* výraz vypočíta, rovnako ako `Enter`.
- *Kópia ako* vyberie tvar a *Kopírovať* vloží hodnotu do schránky v tomto tvare.
- *Zavrieť* zavrie kalkulačku.

## Vedecká

![Vedecká podoba: sqrt(2)*sin(45) vypočítané v stupňoch ako 1, s tlačidlami Stup, Rad a Grad a klávesnicou funkcií](shots/calculator-scientific.svg)

- *Stup*, *Rad* a *Grad* vyberú jednotku, ktorú goniometrické funkcie prijímajú a vracajú.
- Ďalšie funkcie: `ASIN`, `ACOS`, `ATAN`, `SINH`, `COSH`, `TANH`, `ABS`, `CBRT`, `ROOT(x, n)`, `LOG`, `LOG2`, `FACT` a `!` za číslom pre jeho faktoriál. `E` je číslo e.
- `ANS` alebo kláves *Ans* je posledná vyhodnotená hodnota.
- Klávesy pamäte: *MS* uloží hodnotu, *MR* ju vyvolá, *M+* a *M−* k nej pripočítajú a od nej odpočítajú a *MC* ju vymaže.
- *2nd* a *hyp* menia, čo klávesy funkcií píšu: inverzné funkcie a hyperbolické funkcie.

## Programátorská

![Programátorská podoba: 255*3+1 zobrazené ako 2FE, 766, 1 376 a 10 1111 1110 vo štyroch sústavách, veľkosť slova, So znamienkom a klávesnica šestnástkových číslic a bitových operácií](shots/calculator-programming.svg)

- *HEX*, *DEC*, *OCT* a *BIN* vyberú sústavu, v ktorej píšete čísla. Hodnota sa zobrazuje vo všetkých štyroch.
- *QWORD*, *DWORD*, *WORD* a *BYTE* vyberú veľkosť čísla: 64, 32, 16 alebo 8 bitov. Výsledok, ktorý sa nezmestí, sa na túto veľkosť oreže.
- *So znamienkom* číta číslo ako číslo so znamienkom. Bez začiarknutia nie je nikdy záporné.
- Delenie dáva celé číslo.
- Operácie možno písať aj slovami: `AND`, `OR`, `XOR`, `NAND`, `NOR`, `NOT`, `MOD`, `SHL`, `SHR`, `SAR`, `ROL` a `ROR`.
- *Bitová klávesnica* v ponuke *Kalkulačka* zobrazí 64 bitov namiesto kláves. Kliknutie alebo `Space` bit prepne.

## Klávesy

| Kláves | Čo robí |
|---|---|
| `Enter` | Vyhodnotí |
| `Ctrl+F6` | Nasledujúca podoba |
| `Ctrl+1` až `Ctrl+4` | Jednoduchý, Klasická, Vedecká, Programátorská, ak terminál tieto klávesy posiela |
| `Down` na riadku | História výrazov |
| `Esc` | Zavrie kalkulačku |
