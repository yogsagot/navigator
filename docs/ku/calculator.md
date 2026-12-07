# Hesabker

`Ctrl+F6`, an *Amûr > Hesabker*, hesabkerê vedike. Hûn bêjeyekê li ser rêzê dinivîsin û nirxa wê di dema nivîsandinê de tê hesabkirin. `Enter` wê dinirxîne: bêje dikeve dîroka rêzê û nirx hilbijartî dimîne, ji ber vê yekê rakamek hesabeke nû dest pê dike û operatorek ji nirxê berdewam dike.

![Rûyê Sade yê hesabkerê, bi bêjeyekê li ser rêza wê û nirx li binê wê](shots/calculator.svg)

## Çar rû

Hesabker çar rûyan dihewîne, ku ji bendika li jor, ji menuya *Hesabker* tên hilbijartin, an jî bi dubare bitikandina `Ctrl+F6` ku diçe yê din. Rûyê ku we cara dawî bikar anî tê bîrkirin.

- *Sade* hesabkerek ciwanî ye: rakam û çar operasyon.
- *Klasîk* nirxê di pênc şêwazan de bi hev re nîşan dide: dehgirî, şazdehgirî, dualî, heştgirî û nîşandana zanistî.
- *Zanistî* fonksiyon, hilbijartina yekeya goşeyê, bîrek û bersiva dawî lê zêde dike.
- *Bernamesazî* bi hejmarên temam yên mezinahiyeke hilbijartî, di çar bingehan de dixebite.

Di *Sade*, *Zanistî* û *Bernamesazî* de klavyeyeke bişkojkan li binê rêzê wekî klavyeyê tê de dinivîse. Bişkojka fonksiyonê hejmara li ber nîşankerê dipêçe: `9` û paşê `√` `SQRT(9)` dide.

## Bêje

| Hûn dinivîsin | Ew çi ye |
|---|---|
| `12`, `1.5`, `.5`, `1E+3` | Hejmar |
| `$FF`, `0FFh`, `0x1F` | Hejmarên şazdehgirî |
| `101b`, `0b101` | Hejmarên dualî |
| `17o` | Hejmareke heştgirî |
| `+`, `-`, `*`, `/` | Çar operasyon |
| `^` | Hêz: `2^10` |
| `%` | Mayîna dabeşkirina du hejmarên temam |
| `&`, `\|`, `\`, `~` | Bitwise û, an, an-yê-taybet û ne |
| `<<`, `>>` | Şîft |
| `=`, `<>`, `<`, `>`, `<=`, `>=` | Berhevdan, ku 1 an 0 didin |
| `&&`, `\|\|` | Û, an yê du rastiyan |
| `(`, `)` | Kevan |
| `PI` | Hejmara π |

Tîpên mezin û biçûk yek in. Pirkirin û dabeşkirin ji berhevkirin û jêkirinê pêştir in, û hêz ji hemûyan pêştir e.

Fonksiyon ev in: `SIN`, `COS`, `TAN`, `CTAN`, `ARCTAN`, `SQR` (çargoşe), `SQRT` (rehê çargoşe), `LN`, `LG` (logarîtma bi bingeha deh), `EXP`, `SIGN`, û `IF(condition, a, b)`, ku dema şert rast be `a` e û wekî din `b`.

## Klasîk

![Rûyê Klasîk: bêjeya 2*(3+4) û nirxa wê 14 di şêwazên dehgirî, şazdehgirî, dualî, heştgirî û nîşandana hêzê de, bi Kopî wek ku hilbijêre kîjan tê kopîkirin](shots/calculator-classic.svg)

Pênc rêz nirxê di her şêwazekê de nîşan didin; hejmareke ne-temam beşa xwe ya temam di şazdehgirî, dualî û heştgirî de nîşan dide.

- *Hesab bike* bêjeyê dihesibîne, wekî `Enter`.
- *Kopî wek* şêwazê hildibijêre, û *Kopî bike* nirxê di wî şêwazî de datîne ser panoyê.
- *Bigire* hesabkerê digire.

## Zanistî

![Rûyê Zanistî: sqrt(2)*sin(45) di pileyan de wekî 1 hatiye hesabkirin, bi Pile, Radyan û Grad û klavyeya fonksiyonan](shots/calculator-scientific.svg)

- *Pile*, *Radyan* û *Grad* yekeyê hildibijêrin ku fonksiyonên trîgonometrîk digirin û didin.
- Fonksiyonên din: `ASIN`, `ACOS`, `ATAN`, `SINH`, `COSH`, `TANH`, `ABS`, `CBRT`, `ROOT(x, n)`, `LOG`, `LOG2`, `FACT`, û `!` piştî hejmarekê ji bo faktorîyela wê. `E` hejmara e ye.
- `ANS`, an bişkojka *Ans*, nirxa dawî ya hatî nirxandin e.
- Bişkojkên bîrê: *MS* nirxê hiltîne, *MR* vedixwîne, *M+* û *M−* lê zêde dikin û jê derdixin, û *MC* wê paqij dike.
- *2nd* û *hyp* tiştê ku bişkojkên fonksiyonan dinivîsin diguherînin: fonksiyonên berevajî û yên hîperbolîk.

## Bernamesazî

![Rûyê Bernamesazî: 255*3+1 wekî 2FE, 766, 1 376 û 10 1111 1110 di çar bingehan de, mezinahiya bêjeyê, Bi nîşan û klavyeya rakamên şazdehgirî û operasyonên bitan](shots/calculator-programming.svg)

- *HEX*, *DEC*, *OCT* û *BIN* bingehê hildibijêrin ku hûn hejmaran pê dinivîsin. Nirx di her çaran de tê nîşandan.
- *QWORD*, *DWORD*, *WORD* û *BYTE* mezinahiya hejmarê hildibijêrin: 64, 32, 16 an 8 bit. Encama ku nabe tê birîn heta wê mezinahiyê.
- *Bi nîşan* hejmarê wekî bi nîşan dixwîne. Bêyî nîşankirinê, qet neyînî nabe.
- Dabeşkirin hejmareke temam dide.
- Operasyon dikarin wekî bêje jî bên nivîsandin: `AND`, `OR`, `XOR`, `NAND`, `NOR`, `NOT`, `MOD`, `SHL`, `SHR`, `SAR`, `ROL` û `ROR`.
- *Klavyeya bitan*, di menuya *Hesabker* de, 64 bitan li şûna bişkojkan nîşan dide. Klîk an `Space` bitekê vedigerîne.

## Bişkojk

| Bişkojk | Çi dike |
|---|---|
| `Enter` | Dinirxîne |
| `Ctrl+F6` | Rûyê din |
| `Ctrl+1` heta `Ctrl+4` | Sade, Klasîk, Zanistî, Bernamesazî, li cihê ku termînal van bişkojkan dişîne |
| `Down` li ser rêzê | Dîroka bêjeyan |
| `Esc` | Hesabkerê digire |
