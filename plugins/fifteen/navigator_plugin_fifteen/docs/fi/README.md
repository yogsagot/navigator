# 15-peli

Liukulaattapeli: numeroituja laattoja neliössä, jossa on yksi tyhjä kohta, ja laatat liu'utetaan takaisin
järjestykseen, 1 vasempaan yläkulmaan ja tyhjä kohta oikeaan alakulmaan. Valitse `≡ > Pelit > 15-peli`.

## Pelaaminen

- Nuolinäppäin liu'uttaa tyhjän kohdan vieressä olevan laatan siihen: `Left` siirtää tyhjän kohdan oikealla puolella
  olevan laatan vasemmalle.
- Napsautus mihin tahansa laattaan tyhjän kohdan rivillä tai sarakkeessa liu'uttaa sen ja sen ja tyhjän kohdan
  väliset laatat, kunkin yhden paikan verran.
- Laatta, joka on jo paikallaan, piirretään eri värillä.

Siirrot ja aika näkyvät laudan yläpuolella. Kello käynnistyy ensimmäisestä siirrosta ja pysähtyy, kun olet toisessa
ikkunassa. Jokainen sekoitus on ratkaistavissa.

| Näppäin | Mitä se tekee |
|---|---|
| `F2` | Uusi peli |
| `F4` | Parhaat tulokset |
| `F5` | Asetukset |
| `Esc` | Sulje ikkuna |

Samat löytyvät ikkunan *Peli*-valikosta ja sen hiiren oikean painikkeen valikosta.

## Parhaat tulokset

Kunkin laudan koon kymmenen parasta peliä säilytetään: vähiten siirtoja ensin, aika niiden vieressä. Kun peli on
tarpeeksi hyvä listalle, sinulta kysytään nimeäsi.

## Asetukset

Laudan koko: 3 × 3 (kahdeksan laattaa), 4 × 4 (klassinen viisitoista), 5 × 5 tai 6 × 6. OK aloittaa uuden pelin sen
kokoisella laudalla. Koko tallennetaan `navigator.ini`-tiedostoon avaimeksi `size` osioon `[plugin_fifteen]`.
