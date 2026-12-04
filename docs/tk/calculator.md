# Kalkulýator

`Ctrl+F6` ýa-da *Gurallar > Kalkulýator* kalkulýatory açýar. Aňlatmany setire ýazýarsyňyz, onuň bahasy ýazyp
otyran wagtyňyz hasaplanýar. `Enter` aňlatmany netijelendirýär: aňlatma setiriň taryhyna goşulýar, baha bolsa bellenen
galýar, şonuň üçin san täze hasaplamany başladýar, amal bolsa bahadan dowam edýär.

![Kalkulýatoryň Ýönekeý görnüşi, setirinde aňlatma we onuň aşagynda baha](shots/calculator.svg)

## Dört görnüş

Kalkulýatoryň dört görnüşi bar; olar onuň ýokarsyndaky zolakdan, *Kalkulýator* menýusyndan ýa-da indikisine geçmek
üçin `Ctrl+F6` ýene basmak bilen saýlanýar. Ol soňky ulanan görnüşiňizi ýatda saklaýar.

- *Ýönekeý* jübi kalkulýatorydyr: sanlar we dört amal.
- *Klassiki* bahany bäş görnüşde bir wagtda görkezýär: onluk, on altylyk, ikilik, sekizlik we ylmy ýazgy.
- *Ylmy* funksiýalary, burç birligini saýlamagy, ýady we soňky jogaby goşýar.
- *Programmist* saýlanan ölçegli bitin sanlar bilen, dört esasda işleýär.

*Ýönekeý*, *Ylmy* we *Programmist* görnüşlerinde setiriň aşagyndaky düwmeler paneli klawiatura ýaly setire
ýazýar. Funksiýa düwmesi kursoryň öňündäki sany gurşap alýar: `9`, soň `√` `SQRT(9)` berýär.

## Aňlatmalar

| Ýazýanyňyz | Näme ol |
|---|---|
| `12`, `1.5`, `.5`, `1E+3` | Sanlar |
| `$FF`, `0FFh`, `0x1F` | On altylyk sanlar |
| `101b`, `0b101` | Ikilik sanlar |
| `17o` | Sekizlik san |
| `+`, `-`, `*`, `/` | Dört amal |
| `^` | Derejä götermek: `2^10` |
| `%` | Iki bitin sanyň bölünişiniň galyndysy |
| `&`, `\|`, `\`, `~` | Bitleýin we, ýa-da, aýyryjy ýa-da we ýok |
| `<<`, `>>` | Süýşürmeler |
| `=`, `<>`, `<`, `>`, `<=`, `>=` | Deňeşdirmeler, olar 1 ýa-da 0 berýär |
| `&&`, `\|\|` | Iki hakykatyň we, ýa-da |
| `(`, `)` | Ýaýlar |
| `PI` | π sany |

Uly we kiçi harplar birdir. Köpeltmek we bölmek goşmakdan we aýyrmakdan öň, derejä götermek bolsa hemmesinden öň
berjaý edilýär.

Funksiýalar: `SIN`, `COS`, `TAN`, `CTAN`, `ARCTAN`, `SQR` (inedördül), `SQRT` (inedördül kök), `LN`, `LG` (on esasly
logarifm), `EXP`, `SIGN` we `IF(condition, a, b)`; ol şert dogry bolsa `a`, ýogsam `b` bolýar.

## Klassiki

![Klassiki görnüş: 2*(3+4) aňlatmasy we onuň 14 bahasy onluk, on altylyk, ikilik, sekizlik we ýazgy görnüşinde, haýsy görnüşiň göçürilýändigini Göçür saýlaýar](shots/calculator-classic.svg)

Bäş setir bahany her görnüşde görkezýär; bitin bolmadyk sanyň bitin bölegi on altylyk, ikilik we sekizlik
görnüşlerde görkezilýär.

- *Hasaplamak* aňlatmany `Enter` ýaly hasaplaýar.
- *Göçür* görnüşi saýlaýar, *Göçürmek* bolsa bahany şol görnüşde buferde goýýar.
- *Ýapmak* kalkulýatory ýapýar.

## Ylmy

![Ylmy görnüş: sqrt(2)*sin(45) gradusda 1 hökmünde hasaplanan, Gradus, Radian we Grad hem-de funksiýalar paneli](shots/calculator-scientific.svg)

- *Gradus*, *Radian* we *Grad* trigonometrik funksiýalaryň alýan we berýän birligini saýlaýar.
- Goşmaça funksiýalar: `ASIN`, `ACOS`, `ATAN`, `SINH`, `COSH`, `TANH`, `ABS`, `CBRT`, `ROOT(x, n)`, `LOG`, `LOG2`,
  `FACT` we sanyň yz ýanyndaky `!` onuň faktorialy üçin. `E` e sanydyr.
- `ANS` ýa-da *Ans* düwmesi iň soňky hasaplanan bahadyr.
- Ýat düwmeleri: *MS* bahany saklaýar, *MR* ony yzyna getirýär, *M+* we *M−* oňa goşýar we ondan aýyrýar, *MC* bolsa
  ony arassalaýar.
- *2nd* we *hyp* funksiýa düwmeleriniň ýazýanyny çalyşýar: ters funksiýalar we giperbolik funksiýalar.

## Programmist

![Programmist görnüş: 255*3+1 dört esasda 2FE, 766, 1 376 we 10 1111 1110 görnüşinde, söz ölçegi, Alamatly we on altylyk sanlar hem-de bit amallary paneli](shots/calculator-programming.svg)

- *HEX*, *DEC*, *OCT* we *BIN* sanlary haýsy esasda ýazýandygyňyzy saýlaýar. Baha dört esasda hem görkezilýär.
- *QWORD*, *DWORD*, *WORD* we *BYTE* sanyň ölçegini saýlaýar: 64, 32, 16 ýa-da 8 bit. Sygmaýan netije şol ölçege
  çenli kesilýär.
- *Alamatly* sany alamatly hökmünde okaýar. Bellik aýrylsa, ol hiç haçan otrisatel bolmaýar.
- Bölmek bitin san berýär.
- Amallary söz bilen hem ýazyp bolýar: `AND`, `OR`, `XOR`, `NAND`, `NOR`, `NOT`, `MOD`, `SHL`, `SHR`, `SAR`, `ROL` we
  `ROR`.
- *Bitleri öwürýän panel*, *Kalkulýator* menýusynda, düwmeleriň ornuna 64 biti görkezýär. Basyş ýa-da `Space` bitiň
  bahasyny çalyşýar.

## Düwmeler

| Düwme | Näme edýär |
|---|---|
| `Enter` | Hasaplamak |
| `Ctrl+F6` | Indiki görnüş |
| `Ctrl+1` ... `Ctrl+4` | Ýönekeý, Klassiki, Ylmy, Programmist; terminal bu düwmeleri iberýän ýerinde |
| Setirde `Down` | Aňlatmalaryň taryhy |
| `Esc` | Kalkulýatory ýapmak |
