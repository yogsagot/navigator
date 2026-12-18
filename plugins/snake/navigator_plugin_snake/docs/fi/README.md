# Mato

Ohjaa matoa kentällä ruoan luo. Jokainen suupala pidentää sitä yhdellä ja tuo pisteitä; seinään tai itseensä
törmääminen päättää pelin. Valitse `≡ > Pelit > Mato`.

## Pelaaminen

Peli odottaa ensimmäistä nuolinäppäintä. Sen jälkeen mato jatkaa siihen suuntaan, johon se viimeksi käännettiin:

| Näppäin | Mitä se tekee |
|---|---|
| Nuolet | Kääntävät. Kaksi nopeaa käännöstä säilyvät molemmat, joten tiukka U-käännös onnistuu; suoraan taaksepäin kääntymistä ei huomioida |
| `Space`, `F3` | Tauko tai jatka (myös nuoli jatkaa) |
| `F2` | Uusi peli |
| `F4` | Parhaat tulokset |
| `F5` | Asetukset |
| `Esc` | Sulje ikkuna |

Peli pitää itsestään tauon aina, kun siirryt toiseen ikkunaan. Pisteet, madon pituus, nopeus ja tähänastinen paras
tulos näytetään kentän yläpuolella. Täytä koko kenttä, niin voitat.

## Pisteet

Suupala tuo nopeuden verran pisteitä (1–9), seinien ollessa päällä kaksinkertaisesti: nopeammat ja vaikeammat pelit
tuovat enemmän pisteitä.

## Parhaat tulokset

Kymmenen parasta peliä säilytetään, seinien kanssa ja ilman erikseen. Kun peli on tarpeeksi hyvä listalle, sinulta
kysytään nimeäsi.

## Asetukset

| Valinta | Mitä se tekee |
|---|---|
| Nopeus | 1 (hitain) – 9 |
| Seinät | Päällä: kentän reuna päättää pelin. Pois: mato tulee esiin vastakkaiselta puolelta (ja saa puolet pisteistä) |

OK aloittaa uuden pelin. Molemmat tallennetaan `navigator.ini`-tiedostoon osioon `[plugin_snake]` (`speed`,
`walls`).
