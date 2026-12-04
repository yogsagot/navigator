# Klahvid ja värvid

## Klahviseosed

*Valikud > Konfiguratsioon > Klahviseosed* muudab, milline klahv mida teeb. Klahvid on loetletud jaotistes, igaüks
oma tööpaiga jaoks: kõikjal, failihaldur, redaktor, vaatur, dialoogiaknad ja nii edasi.

![Klahviseoste kast: vasakul jaotised, ühe jaotise käsud koos klahvidega ja paremal nupud](shots/key-bindings.svg)

Valige käsk ja vajutage klahvi, mida soovite sellele.

*Salvesta* kirjutab kogu komplekti faili ja *Laadi* loeb ühe. Navigatoriga kaasas on neli komplekti: vaikimisi ning
WordStari, DOS Navigator 1.51 ja Emacsi järgi tehtud komplektid.

Seosed hoitakse failis `keybindings.ini` konfiguratsioonikataloogis. Klahvid, mis liigutavad kursorit loendites ja
tekstis, on kindlad.

## Värvid

*Valikud > Värvid* muudab kasutusel oleva teema värve.

![Värvide kast: valitud rühm File Panel, selle elemendid, esi- ja taustavärv, atribuudid ja teksti näidis](shots/colors.svg)

- *Rühm* ja *Element* valivad, mida värvida.
- *Esiplaan* ja *Taust* valivad kuueteistkümnest värvist; nende kõrval olevad read võtavad mis tahes värvi, nimena
  või kujul `#rrggbb`.
- Viis kasti seavad paksu, tuhmi, kaldkirja, allajoonimise ja pööratud värvid. Kast, milles on `?`, jätab
  atribuudi sellisena, nagu element selle pärib.

Ekraan järgib, kui muudate. *OK* jätab muudatused selle teema jaoks alles; *Loobu* paneb kõik tagasi.

*Salvesta palett* salvestab värvid teie enda teemana, mille leiavad `--theme` ja *Laadi palett*. *Laadi palett*
võtab teise teema värvid.

Teise teema kasutamiseks käivitage Navigator valikuga `--theme NAME`; `--list-themes` nimetab need.
