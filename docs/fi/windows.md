# Ikkunat

Tiedostonhallinnat, katselimet, muokkaimet ja työkalut avautuvat kukin omaan ikkunaansa työpöydälle. Valikko *Ikkuna* järjestää ne.

## Ikkunoiden käyttö

| Näppäin | Mitä se tekee |
|---|---|
| `F9` | Siirtyy seuraavaan ikkunaan |
| `Shift+F9` | Siirtyy edelliseen ikkunaan |
| `Alt+0` | Luettelee ikkunat |
| `Alt+Z` | Suurentaa ikkunan koko työpöydälle ja palauttaa sen |
| `Ctrl+F5` | Siirtää ikkunaa nuolilla tai muuttaa sen kokoa näppäimillä `Shift` ja nuolet; `Enter` pitää sen siinä, `Esc` palauttaa sen |
| `Ctrl+F4` | Sulkee ikkunan |

*Ikkuna > Vierekkäin* ja *Limittäin* järjestävät kaikki ikkunat kerralla, ja *Sulje kaikki* sulkee ne kaikki. Hiirellä ikkunaa raahataan ylälaidasta, sen kokoa muutetaan oikeasta alakulmasta, ja ikkuna tuodaan eteen napsauttamalla sitä.

Jokaisella ikkunalla on numero, joka näkyy ikkunaluettelossa.

## Kaksi näkymää samaan tekstiin

*Ikkuna > Uusi näkymä* tai *Muokkain > Tiedosto > Uusi näkymä* avaa toisen ikkunan edessä olevan muokkaimen tekstille. Molemmat näyttävät saman tekstin: se, mitä kirjoitat toiseen, näkyy toisessa, ja ne jakavat yhden kumoamishistorian ja yhden tallennuksen. Kummallakin on oma kohdistin, vieritys ja lohko, joten voit työskennellä pitkän tiedoston kahdessa kohdassa yhtä aikaa.

## Taustatoiminnot

Kopioinnin, siirron tai poiston voi lähettää taustalle painikkeella *Tausta* sen edistymisikkunassa. Valikkorivillä oleva prosenttiluku näyttää sitten, kuinka pitkällä se on, ja `?` kertoo, että se odottaa vastausta. *Ikkuna > Taustatoiminto* tai prosenttiluvun napsautus tuo edistymisikkunan takaisin; jos käynnissä on useampi toiminto, se luettelee ensin ne, vanhin ensin, ja kohdistin on toiminnossa, joka odottaa vastausta.

## Työpöydän tallennus

*Valinnat > Tallenna työpöytä* tallentaa avoimet ikkunat: jokaisen tiedostonhallinnan paneelien hakemistoineen, näkymineen ja lajitteluineen, jokaisen muokkaimen tiedostoineen ja paikkoineen, jokaisen katselimen tiedostoineen ja paikkoineen, jokaisen taulukon tietueineen, puuikkunan, Taltiot-ikkunan, laskimen, kalenterin sekä kunkin ikkunan paikan. *Valinnat > Lataa työpöytä* sulkee nyt avoimet ikkunat ja palauttaa tallennetut; aktiivinen paneeli pysyy hakemistossa, jossa se nyt on, ellei asetusten sivulla [Käynnistys](settings.md#käynnistys) ole valittuna *Säilytä hakemisto*. Kun siellä on valittuna *Tallenna työpöytä automaattisesti*, työpöytä tallennetaan lopetettaessa ja palautetaan seuraavassa käynnistyksessä; [komentorivillä](command-line.md) annetut hakemistot voittavat tallennetut.

## Ikkunaluettelo

`Alt+0` tai *Ikkuna > Luettelo* luettelee avoimet ikkunat, edessä oleva ensin.

![Ikkunoiden hallinta -ikkuna, jossa on neljä ikkunaa: muokkain, katselin, laskin ja tiedostonhallinta](shots/window-list.svg)

- *OK* tai `Enter` siirtyy kohdistimen kohdalla olevaan ikkunaan.
- Numero siirtyy suoraan ikkunaan, jolla on kyseinen numero.
- *Sulje* sulkee kohdistimen kohdalla olevan ikkunan. Luettelo pysyy auki, joten voit sulkea useita.
- *Peruuta* jättää kaiken ennalleen.

## Komentopaletti

`Alt+Shift+P` tai *Komentopaletti* `≡`-valikossa luettelee jokaisen komennon, joka pätee siinä missä olet: valikkojen kohdat, mukaan lukien aktiivisen ikkunan omat, sekä komennot, joita vain näppäin suorittaa. Kunkin vieressä näkyy sen näppäin, ja komento, jota ei voi nyt suorittaa, on harmaana.

![Komentopaletti, johon on kirjoitettu 'copy', ja kolme siihen täsmäävää komentoa](shots/command-palette.svg)

Kirjoita muutama komennon kirjain järjestyksessä rajataksesi luetteloa. `Enter` suorittaa kohdistimen kohdalla olevan komennon, ja `Esc` sulkee luettelon.
