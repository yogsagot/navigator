# Valintaikkunat

Valintaikkuna pitää näppäimistöä, kunnes suljet sen.

## Näppäimet valintaikkunassa

| Näppäin | Mitä se tekee |
|---|---|
| `Tab`, `Shift+Tab` | Siirtyvät seuraavaan tai edelliseen ohjaimeen |
| `Alt` ja korostettu kirjain | Siirtyy ohjaimeen, jolla on kyseinen kirjain |
| `Enter` | Painaa oletuspainiketta, nuolilla merkittyä |
| `Esc` | Sulkee ikkunan tekemättä mitään |
| `Space` | Valitsee valintaruudun tai valintapainikkeen |
| `Down` rivillä, jonka vieressä on `↓` | Avaa rivin historian |
| `F1` | Näyttää tämän ikkunan ohjeen |

Historialuettelossa `Enter` ottaa kohdan ja `Del` unohtaa sen.

## Tiedoston valinta

Useat komennot kysyvät tiedostoa samalla ikkunalla: nimi rivillä ja sen alla tarkasteltavan paikan tiedostot ja hakemistot.

![Avaa tiedosto -ikkuna: nimirivi, hakemistot vasemmalla ja tiedostot oikealla](shots/file-dialog.svg)

- *Nimi* on tiedoston nimi. Voit kirjoittaa koko polun. Nimi, jossa on `*` tai `?`, tai hakemiston nimi luettelee ne tiedostot sen sijaan, että valitsisi yhden.
- *Tiedostot* luettelee täsmäävät tiedostot. Kirjainten kirjoittaminen siellä löytää nimen, joka alkaa niillä.
- *Hakemistot* luettelee hakemistot; `Enter` hakemistossa siirtyy sen sisään.
- Alareunan kenttä näyttää polun sekä kohdistimen kohdalla olevan tiedoston koon ja päiväyksen.
- *OK* tai `Enter` tiedostossa valitsee sen.

`Left` ja `Right` siirtävät luetteloiden ja painikkeiden välillä.
