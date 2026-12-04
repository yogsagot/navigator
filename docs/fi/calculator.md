# Laskin

`Ctrl+F6` tai *Työkalut > Laskin* avaa laskimen. Kirjoitat lausekkeen riville, ja sen arvo lasketaan kirjoittaessasi.
`Enter` laskee lausekkeen: lauseke menee rivin historiaan ja arvo jää valituksi, joten numero aloittaa uuden
laskun ja operaattori jatkaa arvosta.

![Laskimen Yksinkertainen-ilme: lauseke rivillään ja sen arvo alla](shots/calculator.svg)

## Neljä ilmettä

Laskimella on neljä ilmettä, jotka valitaan yläreunan palkista, *Laskin*-valikosta tai painamalla `Ctrl+F6` uudelleen
seuraavaan siirtymiseksi. Laskin muistaa viimeksi käyttämäsi ilmeen.

- *Yksinkertainen* on taskulaskin: numerot ja neljä peruslaskutoimitusta.
- *Klassinen* näyttää arvon viidessä muodossa yhtä aikaa: desimaalina, heksadesimaalina, binäärinä, oktaalina ja
  tieteellisenä merkintänä.
- *Tieteellinen* lisää funktiot, kulmayksikön valinnan, muistin ja viimeisen vastauksen.
- *Ohjelmoija* laskee valitun kokoisilla kokonaisluvuilla neljässä kantaluvussa.

Ilmeissä *Yksinkertainen*, *Tieteellinen* ja *Ohjelmoija* rivin alla oleva näppäinkenttä kirjoittaa riville kuten
näppäimistö. Funktionäppäin kietoo kohdistinta edeltävän luvun sisäänsä: `9` ja sitten `√` antaa `SQRT(9)`.

## Lausekkeet

| Kirjoitat | Mitä se on |
|---|---|
| `12`, `1.5`, `.5`, `1E+3` | Luvut |
| `$FF`, `0FFh`, `0x1F` | Heksadesimaaliluvut |
| `101b`, `0b101` | Binääriluvut |
| `17o` | Oktaaliluku |
| `+`, `-`, `*`, `/` | Neljä peruslaskutoimitusta |
| `^` | Potenssi: `2^10` |
| `%` | Kahden kokonaisluvun jakojäännös |
| `&`, `\|`, `\`, `~` | Bittitason ja, tai, poissulkeva tai ja ei |
| `<<`, `>>` | Siirrot |
| `=`, `<>`, `<`, `>`, `<=`, `>=` | Vertailut, jotka antavat 1 tai 0 |
| `&&`, `\|\|` | Kahden totuusarvon ja sekä tai |
| `(`, `)` | Sulkeet |
| `PI` | Luku π |

Isot ja pienet kirjaimet ovat samoja. Kerto- ja jakolasku tulevat ennen yhteen- ja vähennyslaskua, ja potenssi
ennen kaikkia.

Funktiot ovat `SIN`, `COS`, `TAN`, `CTAN`, `ARCTAN`, `SQR` (neliö), `SQRT` (neliöjuuri), `LN`, `LG`
(kymmenkantainen logaritmi), `EXP`, `SIGN` ja `IF(ehto, a, b)`, joka on `a`, kun ehto on tosi, ja muuten `b`.

## Klassinen

![Klassinen-ilme: lauseke 2*(3+4) ja sen arvo 14 desimaalina, heksadesimaalina, binäärinä, oktaalina ja eksponenttimuodossa, ja Kopioi-valinta kertoo, mikä niistä kopioidaan](shots/calculator-classic.svg)

Viisi riviä näyttää arvon kussakin muodossa; luku, joka ei ole kokonaisluku, näyttää heksadesimaalina, binäärinä ja
oktaalina kokonaisosansa.

- *Laske* laskee lausekkeen, kuten `Enter`.
- *Kopioi* valitsee muodon, ja *Kopioi* panee arvon leikepöydälle tässä muodossa.
- *Sulje* sulkee laskimen.

## Tieteellinen

![Tieteellinen-ilme: sqrt(2)*sin(45) laskettuna asteina tulokseksi 1, Asteet, Radiaanit ja Goonit sekä funktioiden näppäinkenttä](shots/calculator-scientific.svg)

- *Asteet*, *Radiaanit* ja *Goonit* valitsevat yksikön, jonka trigonometriset funktiot ottavat ja antavat.
- Lisää funktioita: `ASIN`, `ACOS`, `ATAN`, `SINH`, `COSH`, `TANH`, `ABS`, `CBRT`, `ROOT(x, n)`, `LOG`, `LOG2`,
  `FACT`, ja `!` luvun perässä sen kertomaksi. `E` on luku e.
- `ANS` eli näppäin *Ans* on viimeksi laskettu arvo.
- Muistinäppäimet: *MS* tallentaa arvon, *MR* palauttaa sen, *M+* ja *M−* lisäävät siihen ja vähentävät siitä, ja
  *MC* tyhjentää sen.
- *2nd* ja *hyp* muuttavat sitä, mitä funktionäppäimet kirjoittavat: käänteisfunktioita ja hyperbolisia funktioita.

## Ohjelmoija

![Ohjelmoija-ilme: 255*3+1 näytettynä muodoissa 2FE, 766, 1 376 ja 10 1111 1110 neljässä kantaluvussa, sanan koko, Etumerkillinen sekä heksanumeroiden ja bittitoimintojen näppäinkenttä](shots/calculator-programming.svg)

- *HEX*, *DEC*, *OCT* ja *BIN* valitsevat kantaluvun, jolla kirjoitat lukuja. Arvo näytetään kaikissa neljässä.
- *QWORD*, *DWORD*, *WORD* ja *BYTE* valitsevat luvun koon: 64, 32, 16 tai 8 bittiä. Tulos, joka ei mahdu, katkaistaan
  tähän kokoon.
- *Etumerkillinen* lukee luvun etumerkillisenä. Ilman valintaa luku ei ole koskaan negatiivinen.
- Jakolasku antaa kokonaisluvun.
- Operaatiot voi kirjoittaa myös sanoina: `AND`, `OR`, `XOR`, `NAND`, `NOR`, `NOT`, `MOD`, `SHL`, `SHR`,
  `SAR`, `ROL` ja `ROR`.
- *Bittinäppäimistö*, *Laskin*-valikossa, näyttää 64 bittiä näppäinten tilalla. Napsautus tai `Space` kääntää
  bitin.

## Näppäimet

| Näppäin | Mitä se tekee |
|---|---|
| `Enter` | Laske |
| `Ctrl+F6` | Seuraava ilme |
| `Ctrl+1` - `Ctrl+4` | Yksinkertainen, Klassinen, Tieteellinen, Ohjelmoija, jos pääte lähettää nämä näppäimet |
| `Down` rivillä | Lausekkeiden historia |
| `Esc` | Sulje laskin |
