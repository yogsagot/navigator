# Kalkulator

`Ctrl+F6` ali *Orodja > Kalkulator* odpre kalkulator. V vrstico vpišete izraz, njegova vrednost pa se izračuna sproti. `Enter` izraz izračuna: izraz se zapiše v zgodovino vrstice, vrednost ostane izbrana, tako da številka začne nov izračun, operator pa nadaljuje z vrednostjo.

![Preprosti videz kalkulatorja z izrazom v vrstici in vrednostjo pod njo](shots/calculator.svg)

## Štirje videzi

Kalkulator ima štiri videze, ki jih izberete v traku na vrhu, v meniju *Kalkulator* ali s ponovnim pritiskom na `Ctrl+F6`, ki preklopi na naslednjega. Zapomni si videz, ki ste ga uporabili nazadnje.

- *Preprosto* je žepni kalkulator: števke in štiri računske operacije.
- *Klasični* pokaže vrednost hkrati v petih oblikah: desetiško, šestnajstiško, dvojiško, osmiško in znanstveno.
- *Znanstveni* doda funkcije, izbiro enote za kote, pomnilnik in zadnji odgovor.
- *Programerski* računa s celimi števili izbrane velikosti v štirih številskih sistemih.

V videzih *Preprosto*, *Znanstveni* in *Programerski* tipkovnica pod vrstico vpisuje vanjo enako kot tipkovnica računalnika. Funkcijska tipka ovije število pred kazalcem: `9` in nato `√` da `SQRT(9)`.

## Izrazi

| Vpišete | Kaj je |
|---|---|
| `12`, `1.5`, `.5`, `1E+3` | Števila |
| `$FF`, `0FFh`, `0x1F` | Šestnajstiška števila |
| `101b`, `0b101` | Dvojiška števila |
| `17o` | Osmiško število |
| `+`, `-`, `*`, `/` | Štiri računske operacije |
| `^` | Potenca: `2^10` |
| `%` | Ostanek pri deljenju dveh celih števil |
| `&`, `\|`, `\`, `~` | Bitni in, ali, izključni ali ter ne |
| `<<`, `>>` | Premiki |
| `=`, `<>`, `<`, `>`, `<=`, `>=` | Primerjave, ki dajo 1 ali 0 |
| `&&`, `\|\|` | In, ali dveh resničnostnih vrednosti |
| `(`, `)` | Oklepaji |
| `PI` | Število π |

Velike in male črke so enake. Množenje in deljenje imata prednost pred seštevanjem in odštevanjem, potenca pa pred vsemi.

Funkcije so `SIN`, `COS`, `TAN`, `CTAN`, `ARCTAN`, `SQR` (kvadrat), `SQRT` (kvadratni koren), `LN`, `LG` (desetiški logaritem), `EXP`, `SIGN` in `IF(condition, a, b)`, ki je `a`, kadar je pogoj izpolnjen, sicer pa `b`.

## Klasični

![Klasični videz: izraz 2*(3+4) in njegova vrednost 14 v desetiški, šestnajstiški, dvojiški, osmiški in eksponentni obliki; Kopija kot določa, katera se kopira](shots/calculator-classic.svg)

Pet vrstic kaže vrednost v vsaki obliki; število, ki ni celo, pokaže v šestnajstiški, dvojiški in osmiški obliki le celi del.

- *Izračunaj* izračuna izraz, kot `Enter`.
- *Kopija kot* izbere obliko, *Kopija* pa vrednost v tej obliki položi v odložišče.
- *Zapri* zapre kalkulator.

## Znanstveni

![Znanstveni videz: sqrt(2)*sin(45), izračunano v stopinjah kot 1, z gumbi Stop, Rad in Gon ter tipkovnico s funkcijami](shots/calculator-scientific.svg)

- *Stop*, *Rad* in *Gon* izberejo enoto, ki jo trigonometrične funkcije sprejmejo in vrnejo.
- Dodatne funkcije: `ASIN`, `ACOS`, `ATAN`, `SINH`, `COSH`, `TANH`, `ABS`, `CBRT`, `ROOT(x, n)`, `LOG`, `LOG2`, `FACT` in `!` za številom, ki da njegovo fakulteto. `E` je število e.
- `ANS` ali tipka *Ans* je zadnja izračunana vrednost.
- Tipke pomnilnika: *MS* shrani vrednost, *MR* jo prikliče, *M+* in *M−* ji prištejeta in odštejeta, *MC* pa jo izbriše.
- *2nd* in *hyp* spremenita, kaj vpišejo funkcijske tipke: inverzne in hiperbolične funkcije.

## Programerski

![Programerski videz: 255*3+1 prikazano kot 2FE, 766, 1 376 in 10 1111 1110 v štirih številskih sistemih, velikost besede, S predznakom ter tipkovnica s šestnajstiškimi števkami in bitnimi operacijami](shots/calculator-programming.svg)

- *HEX*, *DEC*, *OCT* in *BIN* izberejo številski sistem, v katerem vpisujete števila. Vrednost je prikazana v vseh štirih.
- *QWORD*, *DWORD*, *WORD* in *BYTE* izberejo velikost števila: 64, 32, 16 ali 8 bitov. Rezultat, ki ne gre vanjo, se odreže na to velikost.
- *S predznakom* prebere število kot predznačeno. Če ni potrjeno, število nikoli ni negativno.
- Deljenje da celo število.
- Operacije lahko zapišete tudi z besedami: `AND`, `OR`, `XOR`, `NAND`, `NOR`, `NOT`, `MOD`, `SHL`, `SHR`, `SAR`, `ROL` in `ROR`.
- *Bitna tipkovnica* v meniju *Kalkulator* pokaže 64 bitov namesto tipk. Klik ali `Space` obrne bit.

## Tipke

| Tipka | Kaj naredi |
|---|---|
| `Enter` | Izračuna |
| `Ctrl+F6` | Naslednji videz |
| `Ctrl+1` do `Ctrl+4` | Preprosto, Klasični, Znanstveni, Programerski, kjer terminal pošlje te tipke |
| `Down` v vrstici | Zgodovina izrazov |
| `Esc` | Zapre kalkulator |
