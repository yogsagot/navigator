# Peli

`Alt+F9` tai *Pelit > Tetris ja Pentix* `≡`-valikossa avaa pelin: palat putoavat lasiin, ja täyttynyt rivi katoaa. Tyylejä on kaksi,
Tetris seitsemällä palalla ja Pentix kahdellakymmenelläseitsemällä.

![Navigatorin peli: lasi, jonka pohjalla on paloja ja yksi putoaa, pistemäärä ja painikkeet](shots/game.svg)

## Näppäimet

| Näppäin | Mitä se tekee |
|---|---|
| `Left` tai `Home` | Siirrä palaa vasemmalle |
| `Right` tai `PgUp` | Siirrä palaa oikealle |
| `Up` | Käännä palaa |
| `Down` tai `Space` | Pudota pala |
| `F2` | Aloita uusi peli |
| `F3` | Keskeytä ja jatka |
| `F4` | Näytä Top 10 |
| `F5` | Aseta peli: aloitustaso, tyyli ja esikatselu |
| `Gray +` | Nosta tasoa |
| `Gray *` | Näytä tai piilota seuraava pala |
| `Esc` | Sulje peli |

Peli keskeytyy itsestään, kun siirryt toiseen ikkunaan.

## Top Ten

Kun peli päättyy pistemäärään, joka riittää Top Ten -listalle, sinulta kysytään nimeä, jolla se kirjataan. Jos nimeä
ei anneta tai painetaan *Peruuta*, se kirjataan nimellä *Nimetön*. Kullakin tyylillä on oma luettelonsa.

## Asetukset

`F5` tai *Asetukset*-painike asettaa pelin.

- *Taso* on taso, jolla peli alkaa, välillä *1 - Vauva* - *10 - Hullujenhuone*. Palat putoavat sitä nopeammin,
  mitä korkeampi taso on.
- *Pelin tyyli* on *Klassinen tetris* tai *Pentix*.
- *Palan esikatselu* näyttää seuraavan palan lasin vieressä.
