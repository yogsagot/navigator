# Vertailu

## Hakemistojen vertailu

*Paneeli > Vertaa hakemistoja* vertaa kahden paneelin tiedostoja nimen mukaan.

![Hakemistojen vertailu -ikkuna: mitä verrataan ja mitä tehdään tiedostoille, jotka eroavat](shots/compare-directories.svg)

- *Vertaa kokoa*, *Vertaa aikaa*, *Vertaa määritteitä* ja *Vertaa sisältöä* valitsevat, mikä tekee kahdesta
  samannimisestä tiedostosta samat. Vain *Vertaa sisältöä* lukee tiedostot, ja se kestää kauemmin.
- *Valitse* merkitsee kummassakin paneelissa tiedostot, joille ei ole vastinetta toisessa. Merkittyjen tiedostojen
  kopioiminen toiseen paneeliin saattaa toisen hakemiston ajan tasalle.
- *Poista valinta* poistaa näiden tiedostojen merkinnät.
- *Ikkuna, rekursiivinen* vertaa hakemistoja kaikkine sisältöineen ja avaa Synkronointi-ikkunan.

## Synkronointi

Synkronointi-ikkuna luettelee jokaisen tiedoston, joka on vain toisella puolella tai eroaa, vasemman paneelin
hakemisto vasemmalla. Jokaisella rivillä on toiminto: kopioi oikealle, kopioi vasemmalle, poista tai ohita. Ikkuna
ehdottaa yhtä, ja valikko *Synkronoi* muuttaa sitä kohdistimen alla olevalle riville tai kaikille riveille kerralla.

![Synkronointi-ikkuna: kolme eroavaa tiedostoa, kullakin suunta, johon se kopioitaisiin, sekä koot ja päiväykset molemmilla puolilla](shots/synchronize.svg)

- *Synkronoi*, `F5`, suorittaa toiminnot kysyttyään ensin.
- *Vertaa tiedostoja*, `Enter` tai `F3`, näyttää rivin kaksi tiedostoa rinnakkain.
- *Vertaa uudelleen*, `Ctrl+R`, lukee molemmat hakemistot uudelleen.
- *Näytä vain vasen*, *Näytä vain oikea*, *Näytä erilaiset* ja *Näytä samat* valitsevat, mitkä rivit luetellaan.
- *Puunäkymä*, `Ctrl+T`, luettelee rivit hakemistopuuna.
- *Valinnat* määrittää, miten tiedostoja verrataan, sekä [tiedostomaskin](panels.md#tiedostomaskit), jolla valitaan
  tarkasteltavat tiedostot.

### Valinnat

*Valinnat* Synkronointi-ikkunassa määrittää, mitä verrataan ja miten. *OK* vertaa molemmat hakemistot uudelleen.

- *Maski* valitsee tarkasteltavat tiedostot; tyhjä vertaa kaiken. Kuviot erotetaan merkillä `;`. Merkki `-` kuvion
  edessä jättää sen tiedostot pois, ja `/` kuvion perässä tarkoittaa hakemistoja: `*.py;-.git/`.
- *Ajat ovat samat* kertoo, kuinka lähellä toisiaan kaksi aikaa on oltava: *Täsmälleen, sekunnilleen*, *2 sekunnin
  sisällä (FAT)* tai *Minuutin sisällä (FTP)*.
- *Tai tasan tunnin ero* pitää samoina myös tunnin päässä toisistaan olevat ajat, minkä kesäaikaan siirtyminen
  tekee FAT-levylle.
- *Epäsymm.: oikeasta tulee vasemman kopio* ehdottaa sellaisen poistamista, mitä vain oikealla puolella on, ja
  jokaisen eroavan tiedoston kopioimista oikealle sen mukaan, kumpi on uudempi.

## Tiedostojen vertailu

*Tiedosto > Vertaa tiedostoja* näyttää kaksi tiedostoa rinnakkain erot merkittyinä. Se ottaa aktiivisen paneelin
kaksi merkittyä tiedostoa. Jos mitään ei ole merkitty, se ottaa kohdistimen alla olevan tiedoston ja toisen
paneelin samannimisen tiedoston tai, jos sellaista ei ole, toisen paneelin kohdistimen alla olevan tiedoston.

![Tiedoston kaksi versiota rinnakkain, muuttuneet ja lisätyt rivit merkittyinä](shots/compare-files.svg)
