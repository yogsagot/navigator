# Skaičiuotuvas

`Ctrl+F6` arba *Įrankiai > Skaičiuotuvas* atveria skaičiuotuvą. Eilutėje įvedate reiškinį, o jo reikšmė
skaičiuojama jums rašant. `Enter` įvertina reiškinį: jis patenka į eilutės istoriją, o reikšmė lieka pažymėta,
todėl skaitmuo pradeda naują skaičiavimą, o veiksmo ženklas tęsia skaičiavimą nuo gautos reikšmės.

![Paprasta skaičiuotuvo išvaizda: reiškinys eilutėje ir jo reikšmė po ja](shots/calculator.svg)

## Keturios išvaizdos

Skaičiuotuvas turi keturias išvaizdas. Jas galima pasirinkti juostoje viršuje, iš meniu *Skaičiuotuvas* arba
dar kartą paspaudus `Ctrl+F6`, kad pereitumėte prie kitos. Skaičiuotuvas prisimena paskutinę naudotą išvaizdą.

- *Paprastas* yra kišeninis skaičiuotuvas: skaitmenys ir keturi aritmetikos veiksmai.
- *Klasikinis* rodo reikšmę penkiomis formomis vienu metu: dešimtaine, šešioliktaine, dvejetaine, aštuntaine ir
  moksline užraša.
- *Mokslinis* prideda funkcijas, kampo vieneto pasirinkimą, atmintį ir paskutinį atsakymą.
- *Programuotojo* dirba su sveikaisiais skaičiais pasirinkto dydžio, keturiose skaičiavimo sistemose.

Išvaizdose *Paprastas*, *Mokslinis* ir *Programuotojo* klavišų skydelis po eilute veda į ją tekstą, kaip ir
klaviatūra. Funkcijos klavišas apgaubia skaičių prieš žymeklį: `9`, paskui `√`, duoda `SQRT(9)`.

## Reiškiniai

| Rašote | Kas tai |
|---|---|
| `12`, `1.5`, `.5`, `1E+3` | Skaičiai |
| `$FF`, `0FFh`, `0x1F` | Šešioliktainiai skaičiai |
| `101b`, `0b101` | Dvejetainiai skaičiai |
| `17o` | Aštuntainis skaičius |
| `+`, `-`, `*`, `/` | Keturi aritmetikos veiksmai |
| `^` | Laipsnis: `2^10` |
| `%` | Dviejų sveikųjų skaičių dalybos liekana |
| `&`, `\|`, `\`, `~` | Bitinis „ir“, „arba“, išskirtinis „arba“ ir neiginys |
| `<<`, `>>` | Postūmiai |
| `=`, `<>`, `<`, `>`, `<=`, `>=` | Palyginimai, kurie duoda 1 arba 0 |
| `&&`, `\|\|` | Dviejų teiginių „ir“, „arba“ |
| `(`, `)` | Skliaustai |
| `PI` | Skaičius π |

Didžiosios ir mažosios raidės yra tapačios. Daugyba ir dalyba atliekamos prieš sudėtį ir atimtį, o laipsnis
prieš visus kitus veiksmus.

Funkcijos yra `SIN`, `COS`, `TAN`, `CTAN`, `ARCTAN`, `SQR` (kvadratas), `SQRT` (kvadratinė šaknis), `LN`, `LG`
(dešimtainis logaritmas), `EXP`, `SIGN` ir `IF(condition, a, b)`, kuri lygi `a`, kai sąlyga teisinga, ir `b`
priešingu atveju.

## Klasikinis

![Klasikinė išvaizda: reiškinys 2*(3+4) ir jo reikšmė 14 dešimtaine, šešioliktaine, dvejetaine, aštuntaine ir eksponentine forma, o pasirinkimas Kopijuoti kaip nurodo, kuri forma kopijuojama](shots/calculator-classic.svg)

Penkios eilutės rodo reikšmę kiekviena forma; nesveikasis skaičius šešioliktaine, dvejetaine ir aštuntaine forma
rodomas tik sveikąja dalimi.

- *Įvertinti* apskaičiuoja reiškinį, kaip ir `Enter`.
- Pasirinkimas *Kopijuoti kaip* parenka formą, o mygtukas *Kopijuoti* įdeda reikšmę į iškarpinę ta forma.
- *Užverti* užveria skaičiuotuvą.

## Mokslinis

![Mokslinė išvaizda: sqrt(2)*sin(45), apskaičiuota laipsniais, lygu 1, su Laipsniai, Radianai ir Gradai bei funkcijų klaviatūra](shots/calculator-scientific.svg)

- *Laipsniai*, *Radianai* ir *Gradai* parenka vienetą, kuriuo trigonometrinės funkcijos priima ir pateikia kampus.
- Daugiau funkcijų: `ASIN`, `ACOS`, `ATAN`, `SINH`, `COSH`, `TANH`, `ABS`, `CBRT`, `ROOT(x, n)`, `LOG`, `LOG2`,
  `FACT`, o `!` po skaičiaus duoda jo faktorialą. `E` yra skaičius e.
- `ANS` arba klavišas *Ans* yra paskutinė įvertinta reikšmė.
- Atminties klavišai: *MS* išsaugo reikšmę, *MR* ją atkuria, *M+* ir *M−* prideda prie jos ir atima iš jos, o *MC* ją išvalo.
- *2nd* ir *hyp* pakeičia tai, ką įveda funkcijų klavišai: atvirkštines funkcijas ir hiperbolines.

## Programuotojo

![Programuotojo išvaizda: 255*3+1 rodoma kaip 2FE, 766, 1 376 ir 10 1111 1110 keturiose skaičiavimo sistemose, žodžio dydis, Su ženklu ir šešioliktainių skaitmenų bei bitų veiksmų klaviatūra](shots/calculator-programming.svg)

- *HEX*, *DEC*, *OCT* ir *BIN* parenka skaičiavimo sistemą, kuria įvedate skaičius. Reikšmė rodoma visose
  keturiose.
- *QWORD*, *DWORD*, *WORD* ir *BYTE* parenka skaičiaus dydį: 64, 32, 16 arba 8 bitus. Rezultatas, kuris netelpa,
  apkarpomas iki to dydžio.
- *Su ženklu* skaičių skaito kaip turintį ženklą. Be varnelės jis niekada nėra neigiamas.
- Dalyba duoda sveikąjį skaičių.
- Veiksmus galima rašyti ir žodžiais: `AND`, `OR`, `XOR`, `NAND`, `NOR`, `NOT`, `MOD`, `SHL`, `SHR`, `SAR`,
  `ROL` ir `ROR`.
- *Bitų klaviatūra* meniu *Skaičiuotuvas* rodo 64 bitus vietoj klavišų. Spustelėjimas arba `Space` apverčia bitą.

## Klavišai

| Klavišas | Ką daro |
|---|---|
| `Enter` | Įvertina |
| `Ctrl+F6` | Kita išvaizda |
| `Ctrl+1` iki `Ctrl+4` | Paprastas, Klasikinis, Mokslinis, Programuotojo, kai terminalas šiuos klavišus siunčia |
| `Down` eilutėje | Reiškinių istorija |
| `Esc` | Užveria skaičiuotuvą |
