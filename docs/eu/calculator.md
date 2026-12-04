# Kalkulagailua

`Ctrl+F6` edo *Tresnak > Kalkulagailua* sarrerak kalkulagailua irekitzen du. Adierazpen bat idazten duzu lerroan, eta haren balioa idazten ari zaren bitartean kalkulatzen da. `Enter`-ek ebaluatzen du: adierazpena lerroaren historian sartzen da eta balioa hautatuta geratzen da, beraz digitu batek kalkulu berri bat hasten du eta eragile batek balioari jarraitzen dio.

![Kalkulagailuaren aurpegi Sinplea, adierazpen bat lerroan eta balioa azpian](shots/calculator.svg)

## Lau aurpegiak

Kalkulagailuak lau aurpegi ditu. Goiko zerrendatik, *Kalkulagailua* menutik edo `Ctrl+F6` berriz sakatuta hautatzen dira, hurrengora joateko. Azkenekoz erabilitako aurpegia gogoratzen du.

- *Sinplea* poltsikoko kalkulagailu bat da: digituak eta lau eragiketak.
- *Klasikoa*-k balioa bost formatan erakusten du aldi berean: hamartarra, hamaseitarra, bitarra, zortziarra eta notazio zientifikoa.
- *Zientifikoa*-k funtzioak, angelu-unitatearen aukera, memoria eta azken erantzuna gehitzen ditu.
- *Programazioa*-k aukeratutako tamainako zenbaki osoekin lan egiten du, lau oinarritan.

*Sinplea*, *Zientifikoa* eta *Programazioa* aurpegietan, lerroaren azpiko tekla-padak lerroan idazten du, teklatuak bezala. Funtzio-tekla batek kurtsorearen aurreko zenbakia inguratzen du: `9` eta gero `√` sakatuta `SQRT(9)` lortzen da.

## Adierazpenak

| Idazten duzuna | Zer den |
|---|---|
| `12`, `1.5`, `.5`, `1E+3` | Zenbakiak |
| `$FF`, `0FFh`, `0x1F` | Zenbaki hamaseitarrak |
| `101b`, `0b101` | Zenbaki bitarrak |
| `17o` | Zenbaki zortziar bat |
| `+`, `-`, `*`, `/` | Lau eragiketak |
| `^` | Berredura: `2^10` |
| `%` | Bi zenbaki osoren zatiketaren hondarra |
| `&`, `\|`, `\`, `~` | Bit-mailako eta, edo, edo esklusiboa eta ez |
| `<<`, `>>` | Desplazamenduak |
| `=`, `<>`, `<`, `>`, `<=`, `>=` | Konparazioak, 1 edo 0 ematen dutenak |
| `&&`, `\|\|` | Bi egiazko balioren eta, edo |
| `(`, `)` | Parentesiak |
| `PI` | π zenbakia |

Letra larriak eta xeheak berdinak dira. Biderketa eta zatiketa batuketa eta kenketaren aurretik ebaluatzen dira, eta berredura guztien aurretik.

Funtzioak hauek dira: `SIN`, `COS`, `TAN`, `CTAN`, `ARCTAN`, `SQR` (karratua), `SQRT` (erro karratua), `LN`, `LG` (hamarreko oinarriko logaritmoa), `EXP`, `SIGN`, eta `IF(condition, a, b)`, zeina `a` den baldintza egia denean eta `b` bestela.

## Klasikoa

![Aurpegi Klasikoa: 2*(3+4) adierazpena eta bere 14 balioa formatu hamartarrean, hamaseitarrean, bitarrean, zortziarrean eta berredurazkoan, eta Kopiatu: aukerak zein kopiatzen den hautatzen du](shots/calculator-classic.svg)

Bost lerroek balioa formatu bakoitzean erakusten dute; osoa ez den zenbaki batek bere zati osoa erakusten du hamaseitarrean, bitarrean eta zortziarrean.

- *Ebalua*-k adierazpena kalkulatzen du, `Enter`-ek bezala.
- *Kopiatu:* aukerak formatua hautatzen du, eta *Kopiatu*-k balioa arbelean jartzen du formatu horretan.
- *Itxi*-k kalkulagailua ixten du.

## Zientifikoa

![Aurpegi Zientifikoa: sqrt(2)*sin(45) gradutan kalkulatuta, 1 emaitzarekin, Graduak, Radianak eta Gonak aukerekin eta funtzioen teklatuarekin](shots/calculator-scientific.svg)

- *Graduak*, *Radianak* eta *Gonak* aukerek funtzio trigonometrikoek hartzen eta ematen duten unitatea hautatzen dute.
- Funtzio gehiago: `ASIN`, `ACOS`, `ATAN`, `SINH`, `COSH`, `TANH`, `ABS`, `CBRT`, `ROOT(x, n)`, `LOG`, `LOG2`, `FACT`, eta zenbaki baten ondoren `!` haren faktoriala lortzeko. `E` e zenbakia da.
- `ANS`, edo *Ans* tekla, ebaluatutako azken balioa da.
- Memoria-teklak: *MS*-k balioa gordetzen du, *MR*-k berreskuratzen du, *M+*-k eta *M−*-k gehitzen eta kentzen diote, eta *MC*-k garbitzen du.
- *2nd* eta *hyp* teklek funtzio-teklek idazten dutena aldatzen dute: alderantzizko funtzioak eta funtzio hiperbolikoak.

## Programazioa

![Aurpegi Programazioa: 255*3+1 hau bezala erakutsita, 2FE, 766, 1 376 eta 10 1111 1110, lau oinarrietan, hitzaren tamaina, Zeinuduna eta zifra hamaseitarren eta bit-eragiketen teklatua](shots/calculator-programming.svg)

- *HEX*, *DEC*, *OCT* eta *BIN* aukerek zenbakiak zein oinarritan idazten dituzun hautatzen dute. Balioa lau oinarrietan erakusten da.
- *QWORD*, *DWORD*, *WORD* eta *BYTE* aukerek zenbakiaren tamaina hautatzen dute: 64, 32, 16 edo 8 bit. Sartzen ez den emaitza tamaina horretara mozten da.
- *Zeinuduna*-k zenbakia zeinuduntzat irakurtzen du. Markatu gabe, ez da inoiz negatiboa.
- Zatiketak zenbaki osoa ematen du.
- Eragiketak hitz gisa ere idatz daitezke: `AND`, `OR`, `XOR`, `NAND`, `NOR`, `NOT`, `MOD`, `SHL`, `SHR`, `SAR`, `ROL` eta `ROR`.
- *Bit-teklatua*, *Kalkulagailua* menuan, 64 bitak erakusten ditu teklen lekuan. Klik batek edo `Space`-k bit bat irauli egiten du.

## Teklak

| Tekla | Zer egiten duen |
|---|---|
| `Enter` | Ebaluatu |
| `Ctrl+F6` | Hurrengo aurpegia |
| `Ctrl+1` - `Ctrl+4` | Sinplea, Klasikoa, Zientifikoa, Programazioa, terminalak tekla hauek bidaltzen dituen lekuetan |
| `Down` lerroan | Adierazpenen historia |
| `Esc` | Kalkulagailua itxi |
