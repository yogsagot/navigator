# Kalkylatorn

`Ctrl+F6`, eller *Verktyg > Kalkylator*, öppnar kalkylatorn. Du skriver ett uttryck på raden, och dess värde
räknas ut medan du skriver. `Enter` beräknar det: uttrycket hamnar i radens historik och värdet lämnas markerat,
så en siffra påbörjar en ny beräkning och en operator fortsätter från värdet.

![Kalkylatorns form Enkel, med ett uttryck på raden och värdet under det](shots/calculator.svg)

## De fyra formerna

Kalkylatorn har fyra former, som väljs från listen längs överkanten, från menyn *Kalkylator*, eller genom att
trycka på `Ctrl+F6` igen för att gå till nästa. Den kommer ihåg formen du använde senast.

- *Enkel* är en fickräknare: siffror och de fyra räknesätten.
- *Klassisk* visar värdet i fem former samtidigt: decimalt, hexadecimalt, binärt, oktalt och i
  grundpotensform.
- *Vetenskaplig* lägger till funktioner, ett val av vinkelenhet, ett minne och det senaste svaret.
- *Programmering* räknar med heltal av en vald storlek, i fyra talbaser.

I *Enkel*, *Vetenskaplig* och *Programmering* skriver en knappsats under raden in i den, precis som
tangentbordet. En funktionsknapp omsluter talet före markören: `9` och sedan `√` ger `SQRT(9)`.

## Uttryck

| Du skriver | Vad det är |
|---|---|
| `12`, `1.5`, `.5`, `1E+3` | Tal |
| `$FF`, `0FFh`, `0x1F` | Hexadecimala tal |
| `101b`, `0b101` | Binära tal |
| `17o` | Ett oktalt tal |
| `+`, `-`, `*`, `/` | De fyra räknesätten |
| `^` | En potens: `2^10` |
| `%` | Resten vid division av två heltal |
| `&`, `\|`, `\`, `~` | Bitvis och, eller, exklusivt eller, och inte |
| `<<`, `>>` | Skiftningar |
| `=`, `<>`, `<`, `>`, `<=`, `>=` | Jämförelser, som ger 1 eller 0 |
| `&&`, `\|\|` | Och, eller av två sanningsvärden |
| `(`, `)` | Parenteser |
| `PI` | Talet π |

Stora och små bokstäver är likvärdiga. Multiplikation och division går före addition och subtraktion, och en
potens före dem alla.

Funktionerna är `SIN`, `COS`, `TAN`, `CTAN`, `ARCTAN`, `SQR` (kvadraten), `SQRT` (kvadratroten), `LN`, `LG`
(logaritmen med bas tio), `EXP`, `SIGN`, och `IF(condition, a, b)`, som är `a` när villkoret är sant och `b`
annars.

## Klassisk

![Formen Klassisk: uttrycket 2*(3+4) och dess värde 14 decimalt, hexadecimalt, binärt, oktalt och i exponentform, där Kopia som väljer vilken som kopieras](shots/calculator-classic.svg)

De fem raderna visar värdet i varje form; ett tal som inte är ett heltal visar sin heltalsdel hexadecimalt, binärt
och oktalt.

- *Beräkna* räknar ut uttrycket, som `Enter` gör.
- *Kopia som* väljer formen, och *Kopiera* lägger värdet i urklipp i den formen.
- *Stäng* stänger kalkylatorn.

## Vetenskaplig

![Formen Vetenskaplig: sqrt(2)*sin(45) uträknat i grader till 1, med Grad, Rad och Gon och knappsatsen med funktioner](shots/calculator-scientific.svg)

- *Grad*, *Rad* och *Gon* väljer den enhet som de trigonometriska funktionerna tar emot och ger.
- Fler funktioner: `ASIN`, `ACOS`, `ATAN`, `SINH`, `COSH`, `TANH`, `ABS`, `CBRT`, `ROOT(x, n)`, `LOG`, `LOG2`,
  `FACT`, och `!` efter ett tal för dess fakultet. `E` är talet e.
- `ANS`, eller knappen *Ans*, är det senast beräknade värdet.
- Minnesknapparna: *MS* sparar värdet, *MR* hämtar det, *M+* och *M−* adderar till det och subtraherar från det,
  och *MC* nollställer det.
- *2nd* och *hyp* ändrar vad funktionsknapparna skriver: de inversa funktionerna och de hyperboliska.

## Programmering

![Formen Programmering: 255*3+1 visat som 2FE, 766, 1 376 och 10 1111 1110 i de fyra talbaserna, ordstorleken, Med tecken, och knappsatsen med hexsiffror och bitoperationer](shots/calculator-programming.svg)

- *HEX*, *DEC*, *OCT* och *BIN* väljer den talbas du skriver tal i. Värdet visas i alla fyra.
- *QWORD*, *DWORD*, *WORD* och *BYTE* väljer talets storlek: 64, 32, 16 eller 8 bitar. Ett resultat som inte
  får plats kortas av till den storleken.
- *Med tecken* läser talet som ett tal med tecken. Utan kryss är det aldrig negativt.
- Division ger ett heltal.
- Operationerna kan också skrivas som ord: `AND`, `OR`, `XOR`, `NAND`, `NOR`, `NOT`, `MOD`, `SHL`, `SHR`,
  `SAR`, `ROL` och `ROR`.
- *Bitknappsats*, i menyn *Kalkylator*, visar de 64 bitarna i stället för knapparna. Ett klick eller `Space`
  växlar en bit.

## Tangenter

| Tangent | Vad den gör |
|---|---|
| `Enter` | Beräkna |
| `Ctrl+F6` | Nästa form |
| `Ctrl+1` till `Ctrl+4` | Enkel, Klassisk, Vetenskaplig, Programmering, där terminalen skickar dessa tangenter |
| `Down` på raden | Historiken över uttryck |
| `Esc` | Stäng kalkylatorn |
