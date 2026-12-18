# Miinat

Miinaharava: osa kentän ruuduista kätkee miinan. Avaa jokainen ruutu, joka ei ole miina; avattu ruutu kertoo, montako
miinaa sitä koskettaa. Jos avaat miinan, peli on hävitty. Valitse `≡ > Pelit > Miinat`.

## Pelaaminen

Ensimmäinen ruutusi ei ole koskaan miina, ja se avaa alueen, josta aloittaa. Ruutu, jonka ympärillä ei ole miinoja,
avaa myös naapurinsa. Merkitse lipulla ruutu, josta olet varma; kentän yläpuolella oleva laskuri näyttää jäljellä
olevat miinat lippujesi määrällä vähennettynä.

| Hiiri | Mitä se tekee |
|---|---|
| Vasen painike | Avaa ruudun. Avatussa numerossa, jonka kaikki liput on asetettu, avaa kaikki muut sen ympärillä olevat ruudut |
| Oikea painike | Asettaa ruutuun lipun; uudelleen kysymysmerkin (ks. Asetukset); uudelleen ei mitään |
| Keskipainike | Avaa avatun numeron ympäriltä, kuten vasen painike tekee sen kohdalla |

| Näppäin | Mitä se tekee |
|---|---|
| Nuolet, `Home`, `End`, `PgUp`, `PgDn` | Siirtävät kohdistinta |
| `Space`, `Enter` | Avaa ruudun tai avatun numeron ympäriltä |
| `F`, `Ins` | Lippu, kysymysmerkki, ei mitään |
| `F2` | Uusi peli |
| `F4` | Parhaat ajat |
| `F5` | Asetukset |
| `Esc` | Sulje ikkuna |

Kello käynnistyy ensimmäisestä ruudusta ja pysähtyy, kun olet toisessa ikkunassa.

## Parhaat ajat

Kunkin kentän kymmenen parasta aikaa säilytetään. Kun aika on tarpeeksi hyvä listalle, sinulta kysytään nimeäsi.

## Asetukset

| Valinta | Mitä se tekee |
|---|---|
| Kenttä | Aloittelija (9 × 9, 10 miinaa), Keskitaso (16 × 16, 40 miinaa), Ekspertti (30 × 16, 99 miinaa) tai Oma |
| Leveys, Korkeus, Miinat | Oma kenttä: leveys 5–30, korkeus 5–16, vähintään yksi miina ja yksi vapaa ruutu |
| Kysymysmerkit | Toinen oikea napsautus lippuun tekee siitä kysymysmerkin; pois päältä se poistaa lipun |

OK aloittaa uuden pelin. Asetukset tallennetaan `navigator.ini`-tiedostoon osioon `[plugin_mines]`.
