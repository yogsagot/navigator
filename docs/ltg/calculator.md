# Kalkulators

`Ctrl+F6` voi *Reiki > Kalkulators* attaisa kalkulatoru. Izteiksmi raksta rindā, i juos vārteiba tiek aprēķynuota
rakstūt. `Enter` aprēķynoj izteiksmi: izteiksme īt rindys vāsturē, a vārteiba paliek atzeimōta, tāpēc cipars suoc
jaunu aprēķynu, a operators turpynoj nu vārtebys.

![Kalkulatora Vīnkuoršuo skats ar izteiksmi rindā i vārtebu zam jūs](shots/calculator.svg)

## Četri skati

Kalkulatoram ir četri skati, kurus izavielej nu josla juo augšā, nu izvieļnis *Kalkulators* voi vēļreiz nūspīžūt
`Ctrl+F6`, kab īt iz nuokamū. Kalkulators atguodoj skatu, kuru lītuojot pādejū reizi.

- *Vīnkuoršs* ir kabatys kalkulators: cipari i četras darbeibys.
- *Klasiskais* ruoda vārtebu pīcuos formuos reizē: decimalā, heksadecimalā, bināruo, oktalā i zinuotniskuo pīrakstā.
- *Zinuotniskais* pīvīnoj funkcejis, leknis vīnibys izavieli, atmiņu i pādejū atbyldi.
- *Programātuoja* strādoj ar vysu skaitļim izavielātuo lelumā, četrūs bazēs.

*Vīnkuoršuo*, *Zinuotniskuo* i *Programātuoja* skatā taustenu bloks zam rindys raksta tymā, kai tastatūra. Funkcejis
tausteņs apjem skaitli pyrms kursora: `9` i tod `√` dūd `SQRT(9)`.

## Izteiksmis

| Raksta | Kas tys ir |
|---|---|
| `12`, `1.5`, `.5`, `1E+3` | Skaitli |
| `$FF`, `0FFh`, `0x1F` | Heksadecimalī skaitli |
| `101b`, `0b101` | Bināri skaitli |
| `17o` | Oktals skaitlis |
| `+`, `-`, `*`, `/` | Četras darbeibys |
| `^` | Pakuopja: `2^10` |
| `%` | Divu vysu skaitļu dalejuma atlykums |
| `&`, `\|`, `\`, `~` | Bitu „i”, „voi”, izslēdzūšais „voi” i „na” |
| `<<`, `>>` | Nūbīdis |
| `=`, `<>`, `<`, `>`, `<=`, `>=` | Salaidzynuojumi, kuri dūd 1 voi 0 |
| `&&`, `\|\|` | Divu patiesumu „i” i „voi” |
| `(`, `)` | Īkovys |
| `PI` | Skaitlis π |

Lelī i mozī burti ir vīnaidi. Reizynuošona i dalīšona ir pyrms saskaitīšonys i atnimšonys, a pakuopja ir pyrms
vysu.

Funkcejis ir `SIN`, `COS`, `TAN`, `CTAN`, `ARCTAN`, `SQR` (kvadrats), `SQRT` (kvadrātsakne), `LN`, `LG`
(logaritms pa bazi desmit), `EXP`, `SIGN` i `IF(condition, a, b)`, kura vārteiba ir `a`, ja nūsacejums ir
patiess, i `b` cytaiž.

## Klasiskais

![Klasiskais skats: izteiksme 2*(3+4) i juos vārteiba 14 decimalā, heksadecimalā, bināruo, oktalā i eksponentu formā, ar Kopēt kai, kura izavielej, kura forma tiks nūkopāta](shots/calculator-classic.svg)

Pīcys rindys ruoda vārtebu kotrā formā; skaitlis, kas nav vyss, heksadecimalā, bināruo i oktalā formā ruoda sovu
vysū daļu.

- *Aprēķinuot* aprēķynoj izteiksmi, kai `Enter`.
- *Kopēt kai* izavielej formu, a *Kopēt* īlīk vārtebu storpliktuvē ituo formā.
- *Slēgt* aiztaisa kalkulatoru.

## Zinuotniskais

![Zinuotniskais skats: sqrt(2)*sin(45) aprēķynuots gradūs kai 1, ar Grodi, Radiani i Gradi i funkceju taustenu bloku](shots/calculator-scientific.svg)

- *Grodi*, *Radiani* i *Gradi* izavielej vīnibu, kuru trigonometriskys funkcejis jam i dūd.
- Vēļ funkcejis: `ASIN`, `ACOS`, `ATAN`, `SINH`, `COSH`, `TANH`, `ABS`, `CBRT`, `ROOT(x, n)`, `LOG`, `LOG2`,
  `FACT`, i `!` piec skaitļa tuo faktorialam. `E` ir skaitlis e.
- `ANS` voi tausteņs *Ans* ir pādejuo aprēķynuotuo vārteiba.
- Atmiņys tausteņi: *MS* sagloboj vārtebu, *MR* atsauc ją, *M+* i *M−* pīskaita jai i atnam nu jūs, a *MC* ją
  nūteira.
- *2nd* i *hyp* maina, kū raksta funkceju tausteņi: apgrīztuos funkcejis i hiperboliskuos.

## Programātuoja

![Programātuoja skats: 255*3+1 parūdeits kai 2FE, 766, 1 376 i 10 1111 1110 četrūs bazēs, vuorda lelums, Ar zeimi i heksadecimalū ciparu i bitu darbeibu taustenu bloks](shots/calculator-programming.svg)

- *HEX*, *DEC*, *OCT* i *BIN* izavielej bazi, kurā raksta skaitļus. Vārtebu ruoda vysuos četrūs bazēs.
- *QWORD*, *DWORD*, *Vuords* i *BYTE* izavielej skaitļa lelumu: 64, 32, 16 voi 8 biti. Rezultats, kas nailīk,
  tiek nūgrīzts iz ituo leluma.
- *Ar zeimi* lasa skaitli kai skaitli ar zeimi. Nanūzeimāts, tys nikod nav negativs.
- Dalīšona dūd vysu skaitli.
- Darbeibys var rakstēt ari kai vuordus: `AND`, `OR`, `XOR`, `NAND`, `NOR`, `NOT`, `MOD`, `SHL`, `SHR`,
  `SAR`, `ROL` i `ROR`.
- *Bitu tastatura* izvieļnī *Kalkulators* ruoda 64 bitus taustenu vītā. Klikšķis voi `Space` puorslādz
  bitu.

## Tausteņi

| Tausteņs | Kū dora |
|---|---|
| `Enter` | Aprēķynoj |
| `Ctrl+F6` | Nuokamais skats |
| `Ctrl+1` leidz `Ctrl+4` | Vīnkuoršs, Klasiskais, Zinuotniskais, Programātuoja, kur terminals syuta itūs tausteņus |
| `Down` rindā | Izteiksmju vāsture |
| `Esc` | Aiztaisa kalkulatoru |
