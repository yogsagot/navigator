# Kalkulator

`Ctrl+F6`, ili *Alati > Kalkulator*, otvara kalkulator. Izraz upisujete u redak, a njegova se vrijednost izračunava
dok tipkate. `Enter` ga izračunava: izraz ide u povijest retka, a vrijednost ostaje odabrana, pa znamenka započinje
novi izračun, a operator nastavlja od vrijednosti.

![Jednostavni oblik kalkulatora, s izrazom u retku i vrijednošću ispod njega](shots/calculator.svg)

## Četiri oblika

Kalkulator ima četiri oblika, koji se biraju na traci uz njegov gornji rub, iz izbornika *Kalkulator* ili ponovnim
pritiskom na `Ctrl+F6`, što prelazi na sljedeći. Pamti oblik koji ste zadnji koristili.

- *Jednostavno* je džepni kalkulator: znamenke i četiri računske operacije.
- *Klasični* prikazuje vrijednost istodobno u pet oblika: dekadski, heksadekadski, binarni, oktalni i u znanstvenom
  zapisu.
- *Znanstveni* dodaje funkcije, izbor jedinice za kutove, memoriju i zadnji rezultat.
- *Programerski* radi s cijelim brojevima odabrane veličine, u četiri baze.

U oblicima *Jednostavno*, *Znanstveni* i *Programerski* ploča s tipkama ispod retka upisuje u njega, kao i tipkovnica.
Tipka funkcije obavija broj ispred pokazivača: `9` pa `√` daje `SQRT(9)`.

## Izrazi

| Što pišete | Što je to |
|---|---|
| `12`, `1.5`, `.5`, `1E+3` | Brojevi |
| `$FF`, `0FFh`, `0x1F` | Heksadekadski brojevi |
| `101b`, `0b101` | Binarni brojevi |
| `17o` | Oktalni broj |
| `+`, `-`, `*`, `/` | Četiri računske operacije |
| `^` | Potencija: `2^10` |
| `%` | Ostatak dijeljenja dvaju cijelih brojeva |
| `&`, `\|`, `\`, `~` | Bitovno i, ili, isključivo ili, te ne |
| `<<`, `>>` | Pomaci |
| `=`, `<>`, `<`, `>`, `<=`, `>=` | Usporedbe, koje daju 1 ili 0 |
| `&&`, `\|\|` | I, ili dviju istina |
| `(`, `)` | Zagrade |
| `PI` | Broj π |

Velika i mala slova su isto. Množenje i dijeljenje idu prije zbrajanja i oduzimanja, a potencija prije svega.

Funkcije su `SIN`, `COS`, `TAN`, `CTAN`, `ARCTAN`, `SQR` (kvadrat), `SQRT` (drugi korijen), `LN`, `LG` (logaritam
po bazi deset), `EXP`, `SIGN` i `IF(condition, a, b)`, koja daje `a` kad je uvjet istinit, a inače `b`.

## Klasični

![Klasični oblik: izraz 2*(3+4) i njegova vrijednost 14 dekadski, heksadekadski, binarno, oktalno i u eksponentnom zapisu, a Kopija kao bira koji se kopira](shots/calculator-classic.svg)

Pet redaka prikazuje vrijednost u svakom obliku; broj koji nije cijeli prikazuje svoj cijeli dio heksadekadski,
binarno i oktalno.

- *Izračunaj* izračunava izraz, kao i `Enter`.
- *Kopija kao* bira oblik, a *Kopiraj* stavlja vrijednost u međuspremnik u tom obliku.
- *Zatvori* zatvara kalkulator.

## Znanstveni

![Znanstveni oblik: sqrt(2)*sin(45) izračunato u stupnjevima kao 1, uz Stup, Rad i Gon te tipke funkcija](shots/calculator-scientific.svg)

- *Stup*, *Rad* i *Gon* biraju jedinicu koju trigonometrijske funkcije uzimaju i daju.
- Još funkcija: `ASIN`, `ACOS`, `ATAN`, `SINH`, `COSH`, `TANH`, `ABS`, `CBRT`, `ROOT(x, n)`, `LOG`, `LOG2`, `FACT`
  te `!` iza broja za njegov faktorijel. `E` je broj e.
- `ANS`, ili tipka *Ans*, je zadnja izračunata vrijednost.
- Tipke memorije: *MS* sprema vrijednost, *MR* je dozove, *M+* i *M−* joj pribrajaju i oduzimaju, a *MC* je briše.
- *2nd* i *hyp* mijenjaju što tipke funkcija upisuju: inverzne funkcije i hiperbolne.

## Programerski

![Programerski oblik: 255*3+1 prikazano kao 2FE, 766, 1 376 i 10 1111 1110 u četiri baze, veličina riječi, S predznakom i tipke heksadekadskih znamenaka i bitnih operacija](shots/calculator-programming.svg)

- *HEX*, *DEC*, *OCT* i *BIN* biraju bazu u kojoj upisujete brojeve. Vrijednost se prikazuje u sve četiri.
- *QWORD*, *DWORD*, *Riječ* i *BYTE* biraju veličinu broja: 64, 32, 16 ili 8 bitova. Rezultat koji ne stane
  skraćuje se na tu veličinu.
- *S predznakom* čita broj kao broj s predznakom. Bez kvačice nikad nije negativan.
- Dijeljenje daje cijeli broj.
- Operacije se mogu pisati i riječima: `AND`, `OR`, `XOR`, `NAND`, `NOR`, `NOT`, `MOD`, `SHL`, `SHR`, `SAR`, `ROL` i
  `ROR`.
- *Bitna tipkovnica*, u izborniku *Kalkulator*, umjesto tipki prikazuje 64 bita. Klik ili `Space` preokreće bit.

## Tipke

| Tipka | Što radi |
|---|---|
| `Enter` | Izračunava |
| `Ctrl+F6` | Sljedeći oblik |
| `Ctrl+1` do `Ctrl+4` | Jednostavno, Klasični, Znanstveni, Programerski, ondje gdje terminal šalje te tipke |
| `Down` u retku | Povijest izraza |
| `Esc` | Zatvara kalkulator |
