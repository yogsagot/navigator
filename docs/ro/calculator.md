# Calculatorul

`Ctrl+F6` sau *Utilitare > Calculator* deschide calculatorul. Tastați o expresie pe linie, iar valoarea ei este
calculată pe măsură ce tastați. `Enter` o evaluează: expresia intră în istoricul liniei, iar valoarea rămâne
selectată, astfel încât o cifră începe un calcul nou, iar un operator continuă de la valoare.

![Fața Simplu a calculatorului, cu o expresie pe linie și valoarea ei dedesubt](shots/calculator.svg)

## Cele patru fețe

Calculatorul are patru fețe, alese din banda de sus, din meniul *Calculator* sau apăsând din nou `Ctrl+F6` pentru
a trece la următoarea. Calculatorul ține minte fața folosită ultima dată.

- *Simplu* este un calculator de buzunar: cifrele și cele patru operații.
- *Clasic* afișează valoarea în cinci forme deodată: zecimal, hexazecimal, binar, octal și în notație
  științifică.
- *Științific* adaugă funcții, alegerea unității unghiulare, o memorie și ultimul rezultat.
- *Programare* lucrează cu numere întregi de o mărime aleasă, în patru baze.

În *Simplu*, *Științific* și *Programare*, o tastatură de sub linie scrie în ea, la fel ca tastatura fizică. O
tastă de funcție învelește numărul dinaintea cursorului: `9` urmat de `√` dă `SQRT(9)`.

## Expresii

| Ce scrieți | Ce este |
|---|---|
| `12`, `1.5`, `.5`, `1E+3` | Numere |
| `$FF`, `0FFh`, `0x1F` | Numere hexazecimale |
| `101b`, `0b101` | Numere binare |
| `17o` | Un număr octal |
| `+`, `-`, `*`, `/` | Cele patru operații |
| `^` | O putere: `2^10` |
| `%` | Restul împărțirii a două numere întregi |
| `&`, `\|`, `\`, `~` | Și, sau, sau exclusiv și negație pe biți |
| `<<`, `>>` | Deplasări |
| `=`, `<>`, `<`, `>`, `<=`, `>=` | Comparații, care dau 1 sau 0 |
| `&&`, `\|\|` | Și, sau între două valori de adevăr |
| `(`, `)` | Paranteze |
| `PI` | Numărul π |

Literele mari și mici sunt echivalente. Înmulțirea și împărțirea se fac înaintea adunării și scăderii, iar
ridicarea la putere înaintea tuturor.

Funcțiile sunt `SIN`, `COS`, `TAN`, `CTAN`, `ARCTAN`, `SQR` (pătratul), `SQRT` (rădăcina pătrată), `LN`, `LG`
(logaritmul în baza zece), `EXP`, `SIGN` și `IF(condition, a, b)`, care este `a` când condiția este adevărată și
`b` în caz contrar.

## Clasic

![Fața Clasic: expresia 2*(3+4) și valoarea ei 14 în formă zecimală, hexazecimală, binară, octală și exponențială, cu Copiere ca alegând care dintre ele se copiază](shots/calculator-classic.svg)

Cele cinci linii afișează valoarea în fiecare formă; un număr care nu este întreg își afișează partea întreagă în
hexazecimal, binar și octal.

- *Evaluare* calculează expresia, ca `Enter`.
- *Copiere ca* alege forma, iar *Copiază* pune valoarea în clipboard în acea formă.
- *Închide* închide calculatorul.

## Științific

![Fața Științific: sqrt(2)*sin(45) calculat în grade ca 1, cu Grade, Radiani și Grazi și tastatura de funcții](shots/calculator-scientific.svg)

- *Grade*, *Radiani* și *Grazi* aleg unitatea pe care o primesc și o dau funcțiile trigonometrice.
- Mai multe funcții: `ASIN`, `ACOS`, `ATAN`, `SINH`, `COSH`, `TANH`, `ABS`, `CBRT`, `ROOT(x, n)`, `LOG`, `LOG2`,
  `FACT` și `!` după un număr pentru factorialul lui. `E` este numărul e.
- `ANS`, sau tasta *Ans*, este ultima valoare evaluată.
- Tastele de memorie: *MS* memorează valoarea, *MR* o readuce, *M+* și *M−* adună la ea și scad din ea, iar *MC*
  o golește.
- *2nd* și *hyp* schimbă ce scriu tastele de funcție: funcțiile inverse, respectiv cele hiperbolice.

## Programare

![Fața Programare: 255*3+1 afișat ca 2FE, 766, 1 376 și 10 1111 1110 în cele patru baze, mărimea cuvântului, Cu semn și tastatura cu cifre hexazecimale și operații pe biți](shots/calculator-programming.svg)

- *HEX*, *DEC*, *OCT* și *BIN* aleg baza în care tastați numerele. Valoarea este afișată în toate patru.
- *QWORD*, *DWORD*, *WORD* și *BYTE* aleg mărimea numărului: 64, 32, 16 sau 8 biți. Un rezultat care nu încape
  este trunchiat la acea mărime.
- *Cu semn* citește numărul ca număr cu semn. Nebifată, numărul nu este niciodată negativ.
- Împărțirea dă un număr întreg.
- Operațiile pot fi scrise și ca cuvinte: `AND`, `OR`, `XOR`, `NAND`, `NOR`, `NOT`, `MOD`, `SHL`, `SHR`, `SAR`,
  `ROL` și `ROR`.
- *Tastatură de biți*, din meniul *Calculator*, afișează cei 64 de biți în locul tastelor. Un clic sau `Space`
  inversează un bit.

## Taste

| Tastă | Ce face |
|---|---|
| `Enter` | Evaluează |
| `Ctrl+F6` | Fața următoare |
| `Ctrl+1` până la `Ctrl+4` | Simplu, Clasic, Științific, Programare, acolo unde terminalul trimite aceste taste |
| `Down` pe linie | Istoricul expresiilor |
| `Esc` | Închide calculatorul |
