# Reiknivélin

`Ctrl+F6`, eða *Tól > Reiknivél*, opnar reiknivélina. Þú skrifar segð á línuna og gildi hennar er reiknað um leið og
þú skrifar. `Enter` reiknar hana: segðin fer í feril línunnar og gildið er valið, svo tölustafur hefur nýjan útreikning
og aðgerðarmerki heldur áfram frá gildinu.

![Einfalt útlit reiknivélarinnar, með segð á línunni og gildið undir henni](shots/calculator.svg)

## Fjögur útlit

Reiknivélin hefur fjögur útlit, valin af stikunni efst, úr valmyndinni *Reiknivél* eða með því að ýta aftur á `Ctrl+F6`
til að fara í það næsta. Hún man útlitið sem þú notaðir síðast.

- *Einfalt* er vasareiknir: tölustafir og aðgerðirnar fjórar.
- *Klassísk* sýnir gildið á fimm vegu í einu: tugakerfi, sextándakerfi, tvíundarkerfi, áttundakerfi og staðalform.
- *Vísindaleg* bætir við föllum, vali á hornaeiningu, minni og síðasta svari.
- *Forritun* vinnur með heilar tölur af völdum stærð, í fjórum talnakerfum.

Í *Einfalt*, *Vísindaleg* og *Forritun* skrifar lyklaborð fyrir neðan línuna inn í hana, eins og lyklaborðið gerir.
Fallalykill vefur utan um töluna á undan bendlinum: `9` og svo `√` gefur `SQRT(9)`.

## Segðir

| Þú skrifar | Hvað það er |
|---|---|
| `12`, `1.5`, `.5`, `1E+3` | Tölur |
| `$FF`, `0FFh`, `0x1F` | Sextándakerfistölur |
| `101b`, `0b101` | Tvíundartölur |
| `17o` | Áttundakerfistala |
| `+`, `-`, `*`, `/` | Aðgerðirnar fjórar |
| `^` | Veldi: `2^10` |
| `%` | Afgangur þegar tveimur heilum tölum er deilt |
| `&`, `\|`, `\`, `~` | Bitaaðgerðirnar og, eða, útilokandi eða og ekki |
| `<<`, `>>` | Hliðranir |
| `=`, `<>`, `<`, `>`, `<=`, `>=` | Samanburður, sem gefur 1 eða 0 |
| `&&`, `\|\|` | Og, eða á tveimur sannleiksgildum |
| `(`, `)` | Svigar |
| `PI` | Talan π |

Há- og lágstafir eru eins. Margföldun og deiling gilda á undan samlagningu og frádrætti, og veldi á undan öllu.

Föllin eru `SIN`, `COS`, `TAN`, `CTAN`, `ARCTAN`, `SQR` (annað veldi), `SQRT` (kvaðratrót), `LN`, `LG` (logri með
grunntölu tíu), `EXP`, `SIGN` og `IF(condition, a, b)`, sem er `a` þegar skilyrðið er satt og `b` annars.

## Klassísk

![Klassískt útlit: segðin 2*(3+4) og gildi hennar 14 í tugakerfi, sextándakerfi, tvíundarkerfi, áttundakerfi og staðalformi, þar sem Afrita: velur hvert þeirra er afritað](shots/calculator-classic.svg)

Línurnar fimm sýna gildið í hverju formi; tala sem er ekki heil sýnir heila hlutann í sextándakerfi, tvíundarkerfi og
áttundakerfi.

- *Reikna* reiknar segðina, eins og `Enter`.
- *Afrita* velur formið og *Afrita* setur gildið á klippiborðið í því formi.
- *Loka* lokar reiknivélinni.

## Vísindaleg

![Vísindalegt útlit: sqrt(2)*sin(45) reiknað í gráðum sem 1, með Gráður, Radíanar og Gon og lyklaborði fallanna](shots/calculator-scientific.svg)

- *Gráður*, *Radíanar* og *Gon* velja einingu sem hornaföllin taka og skila.
- Fleiri föll: `ASIN`, `ACOS`, `ATAN`, `SINH`, `COSH`, `TANH`, `ABS`, `CBRT`, `ROOT(x, n)`, `LOG`, `LOG2`, `FACT`, og
  `!` á eftir tölu fyrir aðfeldi hennar. `E` er talan e.
- `ANS`, eða lykillinn *Ans*, er síðasta gildið sem var reiknað.
- Minnislyklarnir: *MS* geymir gildið, *MR* kallar það fram, *M+* og *M−* bæta við það og draga frá því, og *MC*
  hreinsar það.
- *2nd* og *hyp* breyta því sem fallalyklarnir skrifa: andhverfu föllin og breiðbogaföllin.

## Forritun

![Forritunarútlitið: 255*3+1 sýnt sem 2FE, 766, 1 376 og 10 1111 1110 í talnakerfunum fjórum, orðastærðin, Formerkt og lyklaborð sextándastafa og bitaaðgerða](shots/calculator-programming.svg)

- *HEX*, *DEC*, *OCT* og *BIN* velja talnakerfið sem þú skrifar tölur í. Gildið er sýnt í þeim öllum fjórum.
- *QWORD*, *DWORD*, *WORD* og *BYTE* velja stærð tölunnar: 64, 32, 16 eða 8 bita. Niðurstaða sem passar ekki er skorin
  niður í þá stærð.
- *Formerkt* les töluna sem formerkta. Sé hakið tekið af er hún aldrei neikvæð.
- Deiling gefur heila tölu.
- Aðgerðirnar má líka skrifa sem orð: `AND`, `OR`, `XOR`, `NAND`, `NOR`, `NOT`, `MOD`, `SHL`, `SHR`, `SAR`, `ROL` og
  `ROR`.
- *Bitalyklaborð*, í valmyndinni *Reiknivél*, sýnir bitana 64 í stað lyklanna. Smellur eða `Space` snýr bita við.

## Lyklar

| Lykill | Hvað hann gerir |
|---|---|
| `Enter` | Reikna |
| `Ctrl+F6` | Næsta útlit |
| `Ctrl+1` til `Ctrl+4` | Einfalt, Klassísk, Vísindaleg, Forritun, þar sem útstöðin sendir þessa lykla |
| `Down` á línunni | Ferill segða |
| `Esc` | Loka reiknivélinni |
