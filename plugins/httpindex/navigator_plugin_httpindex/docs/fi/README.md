# HTTP-hakemistot

HTTP-hakemistot-laajennus avaa paneeliin verkkopalvelimen hakemistolistauksen: sivut, jotka Apache, nginx, lighttpd, Caddy tai `python -m http.server` tekee hakemistosta, kuten jakelun peilipalvelin, käännöspalvelimen lataukset tai kollegan jaettu kansio. Niiden tiedostot luetellaan kuten hakemiston tiedostot. `F3` näyttää yhden, `F5` kopioi tiedostot sieltä toiseen paneeliin ja `Enter` siirtyy hakemistoon.

## Avaaminen

- `Työkalut > Yhteys > HTTP-hakemisto...` tai *HTTP-hakemisto...* `Alt+F1`/`Alt+F2`-luettelon osassa *Yhteys*: kirjoita
  osoite, kuten `https://mirror.example.org/pub/`.
- Komentoriviltä käynnistettäessä: `nav https://mirror.example.org/pub/`.

`Alt+H` (Katkaise yhteys) sulkee sen, kuten minkä tahansa yhteyden.

## Mitä näytetään

Nimet tulevat sivun linkeistä: jokainen linkki johonkin kyseisessä hakemistossa on kohde, ja `/`-merkkiin päättyvä on hakemisto. Linkit muualle, sivun lajittelulinkit ja sen ylähakemisto jätetään pois. Aika ja koko ovat ne, jotka sivu näyttää. Monet palvelimet pyöristävät koon (`12K`), joten paneelin koot voivat olla likimääräisiä; katseltaessa tai kopioitaessa käytetään palvelimen tarkkaa kokoa.

`F3` lukee suurta tiedostoa pala kerrallaan, kun palvelin sen sallii, joten suuri tiedosto aukeaa heti. Muuten tiedosto haetaan ensin kokonaan. Mitään ei voi kirjoittaa: paneeliin kopiointi, poistaminen, uudelleennimeäminen ja hakemistojen luominen ovat harmaina.

## Salasanat

Salasanaa pyytävä palvelin tarvitsee osoitteeseen käyttäjätunnuksen: `https://ann@files.example.org/private/`. Navigator kysyy silloin salasanaa, ja *Tallenna avainnippuun* säilyttää sen työpöydän avainnipussa. Se lähetetään vain tälle palvelimelle, eikä sitä välitetä sinne, minne palvelin uudelleenohjaa.

Käytä mieluummin `https://`-osoitteita kaikkeen, mikä tarvitsee salasanaa: `http://`:n kautta salasana kulkee salaamattomana.
