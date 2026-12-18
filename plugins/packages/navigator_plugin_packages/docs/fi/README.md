# Paketit

packages-laajennus kertoo, mistä asennetusta paketista tiedosto on peräisin, ja antaa selata, mitä kukin paketti on asentanut. Se lukee järjestelmän omaa pakettitietokantaa: dpkg:n tietokantaa Debianissa ja Ubuntussa, pacmanin tietokantaa Archissa ja rpm:n tietokantaa Fedorassa ja openSUSEssa.

## Paketti-sarake

Valintaikkunassa *Sarakkeiden asetukset* (`Alt+K`) on yksityiskohtaista näkymää varten sarake *Paketti*, aluksi pois päältä: paketti, joka asensi kunkin tiedoston. Tiedostot, joita mikään paketti ei asentanut, ja hakemistot, jotka ovat useiden pakettien yhteisiä, eivät näytä mitään. `Alt+B` (lajittelujärjestys) sisältää vaihtoehdon *paketin mukaan*.

Kun sarake näytetään ensimmäisen kerran, pakettitietokanta luetaan taustalla, mikä vie muutaman sekunnin järjestelmässä, jossa on paljon paketteja; sarake täyttyy, kun lukeminen on valmis. Tietokanta luetaan uudelleen vain sen jälkeen, kun paketteja on asennettu tai poistettu.

## Tämän tiedoston paketti

*Tämän tiedoston paketti* tiedoston hiiren oikean painikkeen valikossa (kohdassa *Laajennukset*) kertoo, mikä paketti sen asensi, versioineen, ja tarjoutuu luettelemaan kaikki kyseisen paketin tiedostot hakuluettelona, jotta voit katsoa tai kopioida niitä; `..` palaa hakemistoon.

Järjestelmässä, jossa `/bin` on linkki hakemistoon `/usr/bin`, tiedosto löytyy riippumatta siitä, kumman kahdesta polusta sen paketti luetteli.

## Asennetut paketit

`Työkalut > Yhteys > Asennetut paketit...` tai osoite `pkg:///` avaa paneelin, jossa on jokainen asennettu paketti asennettuine kokoineen. Paketin sisällä ovat sen asentamat tiedostot hakemistoissaan, sellaisina kuin ne nyt ovat levyllä: `F3` näyttää yhden ja `F5` kopioi sen ulos. Siellä ei voi muuttaa mitään.

Siinä paneelissa hiiren oikean painikkeen valikon (kohdassa *Laajennukset*) *Siirry tiedostoon levyllä* vie paneelin tiedostoon sinne, missä se todella on.
