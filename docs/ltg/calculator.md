# Kalkulators

`Ctrl+F6` voi *Reiki > Kalkulators* attaisa kalkulatoru. Izteiksmi roksta rindā, i juos vierteiba teik aprēķynuota
rakstūt. `Enter` aprēķynoj izteiksmi: izteiksme īt rindys vāsturē, a vierteiba paliek atzeimuota, tuopēc cipars suoc
jaunu aprēķynu, a operators turpynoj nu vierteibys.

![Kalkulatora Vīnkuoršuo skots ar izteiksmi rindā i vierteibu zam jūs](shots/calculator.svg)

## Četri skoti

Kalkulatoram ir četri skoti, kurus izavielej nu josla juo augšā, nu izvieļnis *Kalkulators* voi vēļreiz nūspīžūt
`Ctrl+F6`, kab īt iz nuokamū. Kalkulators atguodoj skotu, kuru lītuojot pādejū reizi.

- *Vīnkuoršs* ir kabatys kalkulators: cipari i četrys darbeibys.
- *Klasiskais* ruoda vierteibu pīcuos formuos reizē: decimalā, heksadecimalā, bināruo, oktalā i zinuotniskuo pīrakstā.
- *Zinuotniskais* pīvīnoj funkcejis, leņķu vīneibys izavieli, atmiņu i pādejū atbyldi.
- *Programātuoja* struodoj ar vysu skaitļim izavielātuo lelumā, četrūs bazēs.

*Vīnkuoršuo*, *Zinuotniskuo* i *Programātuoja* skotā taustenu bloks zam rindys roksta tymā, kai tastatūra. Funkcejis
tausteņs apjem skaitli pyrms kursora: `9` i tod `√` dūd `SQRT(9)`.

## Izteiksmis

| Roksta | Kas tys ir |
|---|---|
| `12`, `1.5`, `.5`, `1E+3` | Skaitli |
| `$FF`, `0FFh`, `0x1F` | Heksadecimalī skaitli |
| `101b`, `0b101` | Bināri skaitli |
| `17o` | Oktals skaitlis |
| `+`, `-`, `*`, `/` | Četrys darbeibys |
| `^` | Pakuopja: `2^10` |
| `%` | Divu vysu skaitļu dalejuma atlykums |
| `&`, `\|`, `\`, `~` | Bitu „i”, „voi”, izslēdzūšais „voi” i „na” |
| `<<`, `>>` | Nūbīdis |
| `=`, `<>`, `<`, `>`, `<=`, `>=` | Salaidzynuojumi, kuri dūd 1 voi 0 |
| `&&`, `\|\|` | Divu patīsumu „i” i „voi” |
| `(`, `)` | Īkovys |
| `PI` | Skaitlis π |

Lelī i mozī burti ir vīnaidi. Reizynuošona i daleišona ir pyrms saskaiteišonys i atnimšonys, a pakuopja ir pyrms
vysu.

Funkcejis ir `SIN`, `COS`, `TAN`, `CTAN`, `ARCTAN`, `SQR` (kvadrats), `SQRT` (kvadrātsakne), `LN`, `LG`
(logaritms pa bazi desmit), `EXP`, `SIGN` i `IF(condition, a, b)`, kura vierteiba ir `a`, ka nūsacejums ir
patīss, i `b` cytaiž.

## Klasiskais

![Klasiskais skots: izteiksme 2*(3+4) i juos vierteiba 14 decimalā, heksadecimalā, bināruo, oktalā i eksponentu formā, ar Kopēt kai, kura izavielej, kura forma tiks nūkopāta](shots/calculator-classic.svg)

Pīcys rindys ruoda vierteibu kotrā formā; skaitlis, kas nav vyss, heksadecimalā, bināruo i oktalā formā ruoda sovu
vysū daļu.

- *Aprēķinuot* aprēķynoj izteiksmi, kai `Enter`.
- *Kopēt kai* izavielej formu, a *Kopēt* īlīk vierteibu storpliktuvē ituo formā.
- *Aiztaisit* aiztaisa kalkulatoru.

## Zinuotniskais

![Zinuotniskais skots: sqrt(2)*sin(45) aprēķynuots gradūs kai 1, ar Grodi, Radiani i Gradi i funkceju taustenu bloku](shots/calculator-scientific.svg)

- *Grodi*, *Radiani* i *Gradi* izavielej vīneibu, kuru trigonometriskys funkcejis jam i dūd.
- Vēļ funkcejis: `ASIN`, `ACOS`, `ATAN`, `SINH`, `COSH`, `TANH`, `ABS`, `CBRT`, `ROOT(x, n)`, `LOG`, `LOG2`,
  `FACT`, i `!` piec skaitļa tuo faktorialam. `E` ir skaitlis e.
- `ANS` voi tausteņs *Ans* ir pādejuo aprēķynuotuo vierteiba.
- Atmiņys tausteņi: *MS* sagloboj vierteibu, *MR* atsauc jū, *M+* i *M−* pīskaita jai i atnam nu jūs, a *MC* jū
  nūteira.
- *2nd* i *hyp* maina, kū roksta funkceju tausteņi: apgrīztuos funkcejis i hiperboliskuos.

## Programātuoja

![Programātuoja skots: 255*3+1 parūdeits kai 2FE, 766, 1 376 i 10 1111 1110 četrūs bazēs, vuorda lelums, Ar zeimi i heksadecimalū ciparu i bitu darbeibu taustenu bloks](shots/calculator-programming.svg)

- *HEX*, *DEC*, *OCT* i *BIN* izavielej bazi, kurā roksta skaitļus. Vārtebu ruoda vysuos četrūs bazēs.
- *QWORD*, *DWORD*, *Vuords* i *BYTE* izavielej skaitļa lelumu: 64, 32, 16 voi 8 biti. Rezultats, kas nailīk,
  teik nūgrīzts iz ituo leluma.
- *Ar zeimi* lasa skaitli kai skaitli ar zeimi. Nanūzeimāts, tys nikod nav negativs.
- Daleišona dūd vysu skaitli.
- Darbeibys var rakstēt ari kai vuordus: `AND`, `OR`, `XOR`, `NAND`, `NOR`, `NOT`, `MOD`, `SHL`, `SHR`,
  `SAR`, `ROL` i `ROR`.
- *Bitu tastatura* izvieļnī *Kalkulators* ruoda 64 bitus taustenu vītā. Klikšķis voi `Space` puorslādz
  bitu.

## Tausteņi

| Tausteņs | Kū dora |
|---|---|
| `Enter` | Aprēķynoj |
| `Ctrl+F6` | Nuokamais skots |
| `Ctrl+1` leidz `Ctrl+4` | Vīnkuoršs, Klasiskais, Zinuotniskais, Programātuoja, kur terminals syuta itūs tausteņus |
| `Down` rindā | Izteiksmju vāsture |
| `Esc` | Aiztaisa kalkulatoru |
