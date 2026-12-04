# Kalkulaator

`Ctrl+F6` või *Tööriistad > Kalkulaator* avab kalkulaatori. Avaldis trükitakse reale ja selle väärtus arvutatakse
trükkimise ajal. `Enter` arvutab avaldise välja: avaldis läheb rea ajalukku ja väärtus jääb valituks, nii et number
alustab uut arvutust ja tehtemärk jätkab väärtusest.

![Kalkulaatori näo Lihtne, rea peal avaldis ja selle all väärtus](shots/calculator.svg)

## Neli nägu

Kalkulaatoril on neli nägu, mida valitakse selle ülaservas olevalt ribalt, menüüst *Kalkulaator* või vajutades uuesti
`Ctrl+F6`, et minna järgmisele. See jätab meelde viimati kasutatud näo.

- *Lihtne* on taskukalkulaator: numbrid ja neli tehet.
- *Klassikaline* näitab väärtust korraga viiel kujul: kümnend-, kuueteistkümnend-, kahend- ja kaheksandsüsteemis ning
  teaduslikus kirjaviisis.
- *Teaduslik* lisab funktsioone, nurgaühiku valiku, mälu ja viimase vastuse.
- *Programmeerija* töötab valitud suurusega täisarvudega neljas arvusüsteemis.

Näol *Lihtne*, *Teaduslik* ja *Programmeerija* trükib rea all olev klahvistik reale nagu klaviatuur. Funktsiooniklahv
mähib kursori ees oleva arvu: `9` ja siis `√` annab `SQRT(9)`.

## Avaldised

| Kirjutate | Mis see on |
|---|---|
| `12`, `1.5`, `.5`, `1E+3` | Arvud |
| `$FF`, `0FFh`, `0x1F` | Kuueteistkümnendarvud |
| `101b`, `0b101` | Kahendarvud |
| `17o` | Kaheksandarv |
| `+`, `-`, `*`, `/` | Neli tehet |
| `^` | Astendamine: `2^10` |
| `%` | Kahe täisarvu jagamise jääk |
| `&`, `\|`, `\`, `~` | Bitiviisi ja, või, välistav või ning eitus |
| `<<`, `>>` | Nihked |
| `=`, `<>`, `<`, `>`, `<=`, `>=` | Võrdlused, mis annavad 1 või 0 |
| `&&`, `\|\|` | Kahe tõeväärtuse ja ning või |
| `(`, `)` | Sulud |
| `PI` | Arv π |

Suur- ja väiketähed on samad. Korrutamine ja jagamine eelnevad liitmisele ja lahutamisele ning astendamine kõigile
teistele.

Funktsioonid on `SIN`, `COS`, `TAN`, `CTAN`, `ARCTAN`, `SQR` (ruut), `SQRT` (ruutjuur), `LN`, `LG` (kümnendlogaritm),
`EXP`, `SIGN` ja `IF(condition, a, b)`, mis on `a`, kui tingimus on tõene, ja muidu `b`.

## Klassikaline

![Näo Klassikaline: avaldis 2*(3+4) ja selle väärtus 14 kümnend-, kuueteistkümnend-, kahend-, kaheksand- ja astmekujul, nupp Kopeeri valib, millist kopeeritakse](shots/calculator-classic.svg)

Viis rida näitavad väärtust igal kujul; mittetäisarv näitab kuueteistkümnend-, kahend- ja kaheksandsüsteemis oma
täisosa.

- *Arvuta* arvutab avaldise välja, nagu `Enter`.
- *Kopeeri* valib kuju ja *Kopeeri* paneb väärtuse sel kujul lõikelauale.
- *Sulge* sulgeb kalkulaatori.

## Teaduslik

![Näo Teaduslik: sqrt(2)*sin(45) arvutatuna kraadides tulemuseks 1, koos nuppudega Kraadid, Radiaanid ja Goonid ning funktsioonide klahvistikuga](shots/calculator-scientific.svg)

- *Kraadid*, *Radiaanid* ja *Goonid* valivad ühiku, mida trigonomeetrilised funktsioonid võtavad ja annavad.
- Rohkem funktsioone: `ASIN`, `ACOS`, `ATAN`, `SINH`, `COSH`, `TANH`, `ABS`, `CBRT`, `ROOT(x, n)`, `LOG`, `LOG2`,
  `FACT` ja `!` arvu järel selle faktoriaali jaoks. `E` on arv e.
- `ANS` ehk klahv *Ans* on viimane välja arvutatud väärtus.
- Mälu klahvid: *MS* salvestab väärtuse, *MR* kutsub selle tagasi, *M+* ja *M−* liidavad sellele ja lahutavad sellest
  ning *MC* tühjendab selle.
- *2nd* ja *hyp* muudavad seda, mida funktsiooniklahvid trükivad: pöördfunktsioone ja hüperboolseid.

## Programmeerija

![Näo Programmeerija: 255*3+1 kujul 2FE, 766, 1 376 ja 10 1111 1110 neljas arvusüsteemis, sõna suurus, Märgiga ning kuueteistkümnendnumbrite ja bitioperatsioonide klahvistik](shots/calculator-programming.svg)

- *HEX*, *DEC*, *OCT* ja *BIN* valivad arvusüsteemi, milles arve trükitakse. Väärtust näidatakse kõigis neljas.
- *QWORD*, *DWORD*, *WORD* ja *BYTE* valivad arvu suuruse: 64, 32, 16 või 8 bitti. Tulemus, mis ei mahu, lõigatakse
  selle suuruseni.
- *Märgiga* loeb arvu märgiga arvuna. Märkimata ei ole see kunagi negatiivne.
- Jagamine annab täisarvu.
- Tehteid võib kirjutada ka sõnadega: `AND`, `OR`, `XOR`, `NAND`, `NOR`, `NOT`, `MOD`, `SHL`, `SHR`, `SAR`, `ROL` ja
  `ROR`.
- *Bittide klahvistik*, menüüs *Kalkulaator*, näitab 64 bitti klahvide asemel. Klõps või `Space` pöörab bitti.

## Klahvid

| Klahv | Mida see teeb |
|---|---|
| `Enter` | Arvutab |
| `Ctrl+F6` | Järgmine nägu |
| `Ctrl+1` kuni `Ctrl+4` | Lihtne, Klassikaline, Teaduslik, Programmeerija, kui terminal need klahvid saadab |
| `Down` real | Avaldiste ajalugu |
| `Esc` | Sulgeb kalkulaatori |
