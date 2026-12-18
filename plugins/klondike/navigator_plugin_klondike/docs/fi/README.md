# Klondike-pasianssi

Pasianssi yhdelle pelaajalle. Valitse `≡ > Pelit > Klondike-pasianssi`.

## Säännöt

Pakka jaetaan seitsemään sarakkeeseen, kunkin viimeinen kortti kuvapuoli ylöspäin; loput ovat nostopakka vasemmassa
yläkulmassa. Siirrä kaikki 52 korttia neljään peruspinoon oikeassa yläkulmassa: kukin alkaa ässällä ja kasvaa samaa
maata nousevasti kuninkaaseen asti.

- Sarakkeissa kortin voi laittaa yhtä arvoa suuremman, toisen värisen kortin päälle (punainen 7 mustan 8:n päälle).
  Näin rakennettu jono siirtyy kokonaisena.
- Tyhjään sarakkeeseen käy vain kuningas (kaikkine sen päälle rakennettuine kortteineen).
- Kun sarakkeen kuvapuoli ylöspäin olevat kortit siirretään pois, niiden alla oleva kortti käännetään.
- Nostopakka jakaa viereiseen poistopinoon yhden tai kolme korttia kerrallaan (ks. Asetukset); vain poistopinon
  päällimmäistä korttia voi pelata. Kun nostopakka on tyhjä, se ottaa poistopinon takaisin ja jakaa uudelleen.

## Pelaaminen

Hiirellä: napsauta korttia nostaaksesi sen yhdessä sen päällä olevien korttien kanssa; napsauta pinoa laskeaksesi ne
siihen. Nostopakan napsauttaminen nostaa kortin. Kaksoisnapsautus lähettää kortin sen peruspinoon.

| Näppäin | Mitä se tekee |
|---|---|
| `Left`, `Right` | Siirtää kohdistinta pinosta pinoon |
| `1`–`7` | Siirtyy kyseiseen sarakkeeseen |
| `Up`, `Down` | Sarakkeessa nostettava kortti (ja sen mukana sen alapuolella olevat) |
| `Enter` | Nostaa tai laskee kohdistimen pinoon |
| `Esc` | Palauttaa nostetut kortit (kun mitään ei ole nostettu: sulkee ikkunan) |
| `Space` | Nostaa nostopakasta |
| `F`, `Ins` | Lähettää kohdistimen kortin sen peruspinoon |
| `Ctrl+Z`, `Alt+Backspace` | Kumoa |
| `F3` | Pelaa loput pois: kun kaikki kortit ovat kuvapuoli ylöspäin, kaikki jäljellä oleva nousee itsestään |
| `F2` | Uusi jako |
| `F4` | Tulokset |
| `F5` | Asetukset |

Nostamasi kortit näkyvät keltaisina. Sarakkeen kuvapuoli alaspäin olevat kortit on koottu yhdeksi kortiksi, jossa on
niiden määrä. Siirrot ja aika näkyvät pöydän yläpuolella; kello käynnistyy ensimmäisestä siirrostasi ja pysähtyy, kun
olet toisessa ikkunassa.

## Tulokset

Kullekin nostotavalle: pelatut ja voitetut jaot, nopein voitto ja vähimmillä siirroilla saatu voitto. Jako lasketaan
pelatuksi heti, kun olet tehnyt siinä siirron.

## Asetukset

*Nosto*: *Yksi kortti kerrallaan* tai *Kolme korttia kerrallaan (vaikeampi)*. OK jakaa uudelleen. Asetus tallennetaan
`navigator.ini`-tiedostoon avaimeksi `draw` osioon `[plugin_klondike]`.
