# Valokuvat

photos-laajennus näyttää paneeleissa, mitä kuvan EXIF-tiedot kertovat, nimeää kuvat sen mukaan, milloin ne on otettu, ja muuntaa monta kuvaa kerralla. Se tarvitsee Pillow'n, Pythonin kuvankäsittelykirjaston (`pip install Pillow`); ilman sitä komennot ovat harmaina ja kertovat sen.

## Paneeleissa

Valintaikkunassa *Sarakkeiden asetukset* (`Alt+K`) on yksityiskohtaista näkymää varten kolme saraketta, aluksi pois päältä:

| Sarake | Mitä se näyttää |
|---|---|
| *Otettu* | Milloin kuva on otettu, kameran tallentamana |
| *Kamera* | Kameran valmistaja ja malli |
| *Pikselit* | Kuvan leveys ja korkeus sellaisena kuin se näkyy (kuva, jonka kamera tallensi käännettynä, näytetään käännettynä) |

`Alt+B` (lajittelujärjestys) sisältää vaihtoehdon *kuvauspäivän mukaan*: kuvat vanhimmasta alkaen, sitten tiedostot, jotka eivät kerro, milloin ne on otettu.

Kuvat luetaan vain silloin, kun jokin näistä sarakkeista on näkyvissä tai paneeli on lajiteltu kuvauspäivän mukaan, joten laajennus ei maksa mitään hakemistossa, jossa et niitä käytä. Luettavia ovat JPEG-, TIFF-, PNG- ja WebP-kuvat sekä (Pillow'n niitä varten tehdyillä laajennuksilla) HEIC- ja AVIF-kuvat.

## Nimeäminen kuvauspäivän mukaan

Merkitse kuvat ja valitse `Työkalut > Laajennukset > Valokuvat (EXIF) > Nimeä kuvauspäivän mukaan...` tai sama kohta kuvan hiiren oikean painikkeen valikossa (kohdassa *Laajennukset*). Se avaa joukkonimeämisen ikkunan (`Alt+A`), jossa kunkin kuvan aikana on sen kuvauspäivä ja nimen maskina `[Y]-[M]-[D]_[h][m][s]`, joten `IMG_4021.jpg` muuttuu nimeksi `2026-07-14_183302.jpg`. Kaikki, mitä ikkuna tekee, on käytettävissä: muuta maskia (`[Y][M][D]_[C:3]`, `[N]_[Y]`...), katso jokainen uusi nimi ennen kuin mitään nimetään uudelleen, ja kumoa nimeäminen näppäimellä `Ctrl+Z`. Kuva, joka ei kerro, milloin se on otettu, käyttää tiedostonsa aikaa.

Maski, jolla aloitit tässä, ei jää ikkunan omaksi maskiksi: seuraava `Alt+A` alkaa siitä, mitä viimeksi käytit siellä.

## Kuvien muuntaminen

Merkitse kuvat ja valitse `Työkalut > Laajennukset > Valokuvat (EXIF) > Muunna kuvia...`:

| Valinta | Mitä se tekee |
|---|---|
| *Käännä pystyyn* | Kääntää jokaisen kuvan sen mukaan, miten kamera tallensi sitä pidetyn, jotta se näkyy oikein päin kaikkialla |
| *Pienennä* | Pienentää kuvan, jonka pisin sivu ylittää annetun pikselimäärän; pienempi jätetään ennalleen |
| *Poista metatiedot* | Jättää pois EXIF-tiedot (kamera, asetukset, kuvauspaikka) ja väriprofiilin. Tee tämä ennen kuvien jakamista |
| *Säilytä tiedostojen ajat* | Uudet tiedostot säilyttävät alkuperäisten muokkausajat |
| *Tiedostomuoto* | Tallentaa JPEG-, PNG-, WebP- tai TIFF-muotoon tai kunkin sen omaan muotoon |
| *Laatu* | JPEG:lle ja WebP:lle: 95 tuskin erottuu alkuperäisestä, pienempi arvo antaa pienemmän tiedoston |
| *Kirjoita* | Alkuperäisten päälle tai uusiksi tiedostoiksi, joiden nimeen on lisätty pääte (`photo_edited.jpg`) |

JPEG:n tallentaminen uudelleen heikentää laatua hieman joka kerta, valittiinpa mitä tahansa. Muuntaminen toiseen muotoon kirjoittaa uuden tiedoston (`photo.png`) ja jättää alkuperäisen. Jokainen kuva kirjoitetaan kokonaan tai ei lainkaan: epäonnistunut kuva luetellaan lopussa, ja muut tehdään valmiiksi.
