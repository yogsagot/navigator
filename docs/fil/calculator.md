# Ang calculator

Binubuksan ng `Ctrl+F6`, o ng *Mga Utility > Calculator*, ang calculator. Magta-type ka ng expression sa linya, at
kinukuwenta ang halaga nito habang nagta-type ka. Kinukuwenta ito ng `Enter`: napupunta ang expression sa history ng
linya at nananatiling napili ang halaga, kaya ang isang digit ay nagsisimula ng bagong kuwentahan at ang isang operator
ay nagpapatuloy mula sa halaga.

![Ang Simple na mukha ng calculator, na may expression sa linya nito at ang halaga sa ilalim](shots/calculator.svg)

## Ang apat na mukha

May apat na mukha ang calculator, na pinipili mula sa strip sa itaas nito, mula sa menu na *Calculator*, o sa muling
pagpindot ng `Ctrl+F6` para pumunta sa susunod. Natatandaan nito ang huling mukhang ginamit mo.

- Ang *Simple* ay pocket calculator: mga digit at ang apat na operasyon.
- Ipinapakita ng *Klasiko* ang halaga sa limang anyo nang sabay: decimal, hexadecimal, binary, octal at scientific
  notation.
- Nagdaragdag ang *Sayantipiko* ng mga function, pagpili ng yunit ng anggulo, isang memory at ang huling sagot.
- Gumagana ang *Programming* sa mga buong numero na may napiling laki, sa apat na base.

Sa *Simple*, *Sayantipiko* at *Programming*, isang pad ng mga key sa ilalim ng linya ang nagta-type dito, gaya ng
keyboard. Binabalot ng isang function key ang numerong nasa harap ng cursor: ang `9` at pagkatapos ay `√` ay nagbibigay
ng `SQRT(9)`.

## Mga expression

| Isinusulat mo | Ano ito |
|---|---|
| `12`, `1.5`, `.5`, `1E+3` | Mga numero |
| `$FF`, `0FFh`, `0x1F` | Mga hexadecimal na numero |
| `101b`, `0b101` | Mga binary na numero |
| `17o` | Isang octal na numero |
| `+`, `-`, `*`, `/` | Ang apat na operasyon |
| `^` | Isang power: `2^10` |
| `%` | Ang natira sa paghahati ng dalawang buong numero |
| `&`, `\|`, `\`, `~` | Bitwise na and, or, exclusive or, at not |
| `<<`, `>>` | Mga shift |
| `=`, `<>`, `<`, `>`, `<=`, `>=` | Mga paghahambing, na nagbibigay ng 1 o 0 |
| `&&`, `\|\|` | And, or ng dalawang katotohanan |
| `(`, `)` | Mga panaklong |
| `PI` | Ang numerong π |

Pareho ang malalaki at maliliit na titik. Nauuna ang pagpaparami at paghahati sa pagdaragdag at pagbabawas, at nauuna
sa lahat ang power.

Ang mga function ay `SIN`, `COS`, `TAN`, `CTAN`, `ARCTAN`, `SQR` (ang parisukat), `SQRT` (ang kuwadradong ugat), `LN`,
`LG` (ang logarithm sa base sampu), `EXP`, `SIGN`, at `IF(condition, a, b)`, na `a` kapag totoo ang kondisyon at `b`
kung hindi.

## Klasiko

![Ang mukhang Klasiko: ang expression na 2*(3+4) at ang halaga nitong 14 sa decimal, hexadecimal, binary, octal at exponent, kung saan pinipili ng Kopya sa kung alin ang kokopyahin](shots/calculator-classic.svg)

Ipinapakita ng limang linya ang halaga sa bawat anyo; ang numerong hindi buo ay ipinapakita ang buong bahagi nito sa
hexadecimal, binary at octal.

- Kinukuwenta ng *Kuwentahin* ang expression, gaya ng `Enter`.
- Pinipili ng *Kopya sa* ang anyo, at inilalagay ng *Kopyahin* ang halaga sa clipboard sa anyong iyon.
- Isinasara ng *Isara* ang calculator.

## Sayantipiko

![Ang mukhang Sayantipiko: ang sqrt(2)*sin(45) na kinuwenta sa degree bilang 1, na may Deg, Rad at Grad at ang keypad ng mga function](shots/calculator-scientific.svg)

- Pinipili ng *Deg*, *Rad* at *Grad* ang yunit na tinatanggap at ibinibigay ng mga trigonometric function.
- Iba pang function: `ASIN`, `ACOS`, `ATAN`, `SINH`, `COSH`, `TANH`, `ABS`, `CBRT`, `ROOT(x, n)`, `LOG`, `LOG2`,
  `FACT`, at ang `!` pagkatapos ng numero para sa factorial nito. Ang `E` ay ang numerong e.
- Ang `ANS`, o ang key na *Ans*, ay ang huling kinuwentang halaga.
- Ang mga memory key: iniimbak ng *MS* ang halaga, binabalikan ito ng *MR*, dinadagdagan at binabawasan ito ng *M+* at
  *M−*, at binubura ito ng *MC*.
- Binabago ng *2nd* at *hyp* ang tina-type ng mga function key: ang mga inverse na function, at ang mga hyperbolic.

## Programming

![Ang mukhang Programming: ang 255*3+1 na ipinapakita bilang 2FE, 766, 1 376 at 10 1111 1110 sa apat na base, ang laki ng word, May sign, at ang keypad ng mga hex digit at bit operation](shots/calculator-programming.svg)

- Pinipili ng *HEX*, *DEC*, *OCT* at *BIN* ang base na ginagamit mo sa pagta-type ng mga numero. Ipinapakita ang halaga
  sa lahat ng apat.
- Pinipili ng *QWORD*, *DWORD*, *WORD* at *BYTE* ang laki ng numero: 64, 32, 16 o 8 bit. Ang resultang hindi kasya ay
  pinuputol sa laking iyon.
- Binabasa ng *May sign* ang numero bilang may sign. Kapag walang tsek, hindi ito kailanman negatibo.
- Buong numero ang resulta ng paghahati.
- Maaari ring isulat bilang mga salita ang mga operasyon: `AND`, `OR`, `XOR`, `NAND`, `NOR`, `NOT`, `MOD`, `SHL`, `SHR`,
  `SAR`, `ROL` at `ROR`.
- Ipinapakita ng *Keypad ng bit*, sa menu na *Calculator*, ang 64 na bit kapalit ng mga key. Binabaligtad ng click o ng
  `Space` ang isang bit.

## Mga key

| Key | Ano ang ginagawa nito |
|---|---|
| `Enter` | Kuwentahin |
| `Ctrl+F6` | Ang susunod na mukha |
| `Ctrl+1` hanggang `Ctrl+4` | Simple, Klasiko, Sayantipiko, Programming, kung saan ipinapadala ng terminal ang mga key na ito |
| `Down` sa linya | Ang history ng mga expression |
| `Esc` | Isara ang calculator |
