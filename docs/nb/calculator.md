# Kalkulatoren

`Ctrl+F6`, eller *Verktøy > Kalkulator*, åpner kalkulatoren. Du skriver et uttrykk på linjen, og verdien regnes ut
mens du skriver. `Enter` beregner det: uttrykket legges i linjens historikk og verdien blir stående merket, slik at
et siffer starter en ny utregning og en operator fortsetter fra verdien.

![Kalkulatorens Enkel-utseende, med et uttrykk på linjen og verdien under](shots/calculator.svg)

## De fire utseendene

Kalkulatoren har fire utseender, som velges fra stripen langs toppen, fra menyen *Kalkulator*, eller ved å trykke
`Ctrl+F6` igjen for å gå til det neste. Den husker utseendet du brukte sist.

- *Enkel* er en lommekalkulator: sifre og de fire regneartene.
- *Klassisk* viser verdien i fem former samtidig: desimal, heksadesimal, binær, oktal og vitenskapelig notasjon.
- *Vitensk.* legger til funksjoner, et valg av vinkelenhet, et minne og det siste svaret.
- *Programmering* regner med heltall av en valgt størrelse, i fire tallsystemer.

I *Enkel*, *Vitensk.* og *Programmering* skriver et tastefelt under linjen inn i den, slik tastaturet gjør. En
funksjonstast omslutter tallet før markøren: `9` og så `√` gir `SQRT(9)`.

## Uttrykk

| Du skriver | Hva det er |
|---|---|
| `12`, `1.5`, `.5`, `1E+3` | Tall |
| `$FF`, `0FFh`, `0x1F` | Heksadesimale tall |
| `101b`, `0b101` | Binære tall |
| `17o` | Et oktalt tall |
| `+`, `-`, `*`, `/` | De fire regneartene |
| `^` | En potens: `2^10` |
| `%` | Resten ved deling av to heltall |
| `&`, `\|`, `\`, `~` | Bitvis og, eller, eksklusivt eller og ikke |
| `<<`, `>>` | Skift |
| `=`, `<>`, `<`, `>`, `<=`, `>=` | Sammenligninger, som gir 1 eller 0 |
| `&&`, `\|\|` | Og, eller av to sannhetsverdier |
| `(`, `)` | Parenteser |
| `PI` | Tallet π |

Store og små bokstaver er det samme. Multiplikasjon og divisjon går foran addisjon og subtraksjon, og en potens
foran alle.

Funksjonene er `SIN`, `COS`, `TAN`, `CTAN`, `ARCTAN`, `SQR` (kvadratet), `SQRT` (kvadratroten), `LN`, `LG`
(logaritmen med grunntall ti), `EXP`, `SIGN`, og `IF(betingelse, a, b)`, som er `a` når betingelsen er sann og `b`
ellers.

## Klassisk

![Klassisk-utseendet: uttrykket 2*(3+4) og verdien 14 i desimal, heksadesimal, binær, oktal og eksponentform, der Kopi som velger hvilken som kopieres](shots/calculator-classic.svg)

De fem linjene viser verdien i hver form; et tall som ikke er helt, viser heltallsdelen sin i heksadesimal,
binær og oktal.

- *Beregn* regner ut uttrykket, slik `Enter` gjør.
- *Kopi som* velger formen, og *Kopi* legger verdien på utklippstavlen i den formen.
- *Lukk* lukker kalkulatoren.

## Vitensk.

![Vitensk.-utseendet: sqrt(2)*sin(45) regnet ut i grader som 1, med Grad, Rad og Gon og tastefeltet med funksjoner](shots/calculator-scientific.svg)

- *Grad*, *Rad* og *Gon* velger enheten de trigonometriske funksjonene tar og gir.
- Flere funksjoner: `ASIN`, `ACOS`, `ATAN`, `SINH`, `COSH`, `TANH`, `ABS`, `CBRT`, `ROOT(x, n)`, `LOG`, `LOG2`,
  `FACT`, og `!` etter et tall for fakultetet. `E` er tallet e.
- `ANS`, eller tasten *Ans*, er den siste verdien som ble beregnet.
- Minnetastene: *MS* lagrer verdien, *MR* henter den frem, *M+* og *M−* legger til og trekker fra, og *MC* tømmer
  den.
- *2nd* og *hyp* endrer hva funksjonstastene skriver: de inverse funksjonene, og de hyperbolske.

## Programmering

![Programmering-utseendet: 255*3+1 vist som 2FE, 766, 1 376 og 10 1111 1110 i de fire tallsystemene, ordstørrelsen, Med fortegn, og tastefeltet med heksadesimale sifre og bitoperasjoner](shots/calculator-programming.svg)

- *HEX*, *DEC*, *OCT* og *BIN* velger tallsystemet du skriver tall i. Verdien vises i alle fire.
- *QWORD*, *DWORD*, *WORD* og *BYTE* velger størrelsen på tallet: 64, 32, 16 eller 8 biter. Et resultat som ikke
  passer, kuttes til den størrelsen.
- *Med fortegn* leser tallet som et tall med fortegn. Uten avmerking er det aldri negativt.
- Divisjon gir et heltall.
- Operasjonene kan også skrives som ord: `AND`, `OR`, `XOR`, `NAND`, `NOR`, `NOT`, `MOD`, `SHL`, `SHR`, `SAR`,
  `ROL` og `ROR`.
- *Bit-tastatur*, i menyen *Kalkulator*, viser de 64 bitene i stedet for tastene. Et klikk eller `Space` vender en
  bit.

## Taster

| Tast | Hva den gjør |
|---|---|
| `Enter` | Beregn |
| `Ctrl+F6` | Neste utseende |
| `Ctrl+1` til `Ctrl+4` | Enkel, Klassisk, Vitensk., Programmering, der terminalen sender disse tastene |
| `Down` på linjen | Historikken over uttrykk |
| `Esc` | Lukk kalkulatoren |
