# Lommeregneren

`Ctrl+F6` eller *Værktøjer > Lommeregner* åbner lommeregneren. Du skriver et udtryk på linjen, og dets værdi beregnes, mens du skriver. `Enter` beregner det: udtrykket kommer i linjens historik, og værdien står markeret, så et ciffer starter en ny beregning, og en operator fortsætter fra værdien.

![Lommeregnerens flade Enkel med et udtryk på linjen og værdien under det](shots/calculator.svg)

## De fire flader

Lommeregneren har fire flader, som vælges fra striben øverst, fra menuen *Lommeregner* eller ved at trykke på `Ctrl+F6` igen for at gå til den næste. Den husker den flade, du brugte sidst.

- *Enkel* er en lommeregner til lommen: cifre og de fire regningsarter.
- *Klassisk* viser værdien i fem former på én gang: decimal, hexadecimal, binær, oktal og videnskabelig notation.
- *Videnskabelig* tilføjer funktioner, et valg af vinkelenhed, en hukommelse og det sidste svar.
- *Programmering* arbejder med hele tal af en valgt størrelse i fire talsystemer.

I *Enkel*, *Videnskabelig* og *Programmering* skriver en tastegruppe under linjen ind i den, som tastaturet gør. En funktionstast sætter funktionen om tallet før markøren: `9` og derefter `√` giver `SQRT(9)`.

## Udtryk

| Du skriver | Hvad det er |
|---|---|
| `12`, `1.5`, `.5`, `1E+3` | Tal |
| `$FF`, `0FFh`, `0x1F` | Hexadecimale tal |
| `101b`, `0b101` | Binære tal |
| `17o` | Et oktalt tal |
| `+`, `-`, `*`, `/` | De fire regningsarter |
| `^` | En potens: `2^10` |
| `%` | Resten af en division af to hele tal |
| `&`, `\|`, `\`, `~` | Bitvis og, eller, eksklusiv eller og ikke |
| `<<`, `>>` | Skift |
| `=`, `<>`, `<`, `>`, `<=`, `>=` | Sammenligninger, som giver 1 eller 0 |
| `&&`, `\|\|` | Og, eller af to sandhedsværdier |
| `(`, `)` | Parenteser |
| `PI` | Tallet π |

Store og små bogstaver er ens. Multiplikation og division kommer før addition og subtraktion, og en potens før dem alle.

Funktionerne er `SIN`, `COS`, `TAN`, `CTAN`, `ARCTAN`, `SQR` (kvadratet), `SQRT` (kvadratroden), `LN`, `LG` (logaritmen med grundtal ti), `EXP`, `SIGN` og `IF(condition, a, b)`, som er `a`, når betingelsen er sand, og ellers `b`.

## Klassisk

![Fladen Klassisk: udtrykket 2*(3+4) og dets værdi 14 som decimal, hexadecimal, binær, oktal og eksponentform, hvor Kopi som vælger, hvilken der kopieres](shots/calculator-classic.svg)

De fem linjer viser værdien i hver form. Et tal, der ikke er helt, viser sin heltalsdel som hexadecimal, binær og oktal.

- *Beregn* beregner udtrykket, som `Enter` gør.
- *Kopi som* vælger formen, og *Kopiér* lægger værdien i denne form på udklipsholderen.
- *Luk* lukker lommeregneren.

## Videnskabelig

![Fladen Videnskabelig: sqrt(2)*sin(45) beregnet i grader som 1, med Grad, Rad og Gon og tastegruppen med funktioner](shots/calculator-scientific.svg)

- *Grad*, *Rad* og *Gon* vælger den enhed, trigonometriske funktioner tager og giver.
- Flere funktioner: `ASIN`, `ACOS`, `ATAN`, `SINH`, `COSH`, `TANH`, `ABS`, `CBRT`, `ROOT(x, n)`, `LOG`, `LOG2`, `FACT` og `!` efter et tal for dets fakultet. `E` er tallet e.
- `ANS` eller tasten *Ans* er den sidst beregnede værdi.
- Hukommelsestasterne: *MS* gemmer værdien, *MR* henter den, *M+* og *M−* lægger til den og trækker fra den, og *MC* rydder den.
- *2nd* og *hyp* ændrer, hvad funktionstasterne skriver: de inverse funktioner og de hyperbolske.

## Programmering

![Fladen Programmering: 255*3+1 vist som 2FE, 766, 1 376 og 10 1111 1110 i de fire talsystemer, ordstørrelsen, Med fortegn og tastegruppen med hex-cifre og bitoperationer](shots/calculator-programming.svg)

- *HEX*, *DEC*, *OCT* og *BIN* vælger det talsystem, du skriver tal i. Værdien vises i alle fire.
- *QWORD*, *DWORD*, *WORD* og *BYTE* vælger tallets størrelse: 64, 32, 16 eller 8 bit. Et resultat, der ikke passer, afkortes til denne størrelse.
- *Med fortegn* læser tallet med fortegn. Uden afkrydsning er det aldrig negativt.
- Division giver et helt tal.
- Operationerne kan også skrives som ord: `AND`, `OR`, `XOR`, `NAND`, `NOR`, `NOT`, `MOD`, `SHL`, `SHR`, `SAR`, `ROL` og `ROR`.
- *Bit-tastatur* i menuen *Lommeregner* viser de 64 bit i stedet for tasterne. Et klik eller `Space` vender en bit.

## Taster

| Tast | Hvad den gør |
|---|---|
| `Enter` | Beregn |
| `Ctrl+F6` | Den næste flade |
| `Ctrl+1` til `Ctrl+4` | Enkel, Klassisk, Videnskabelig, Programmering, hvor terminalen sender disse taster |
| `Down` på linjen | Historikken over udtryk |
| `Esc` | Luk lommeregneren |
