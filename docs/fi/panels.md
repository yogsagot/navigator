# Paneelit

Tiedostonhallinta näyttää kaksi paneelia vierekkäin, ja kumpikin luettelee yhden hakemiston tiedostot. Toinen niistä on aktiivinen: siinä on kohdistinpalkki, komennot toimivat sen tiedostoilla, ja useimmiten ne ehdottavat toisen paneelin hakemistoa tuloksen kohteeksi.

![Paneeli: ensin hakemistot, sitten tiedostot kokoineen sekä kolme riviä kohdistimen kohdalla olevasta tiedostosta](shots/panel.svg)

## Liikkuminen

| Näppäin | Mitä se tekee |
|---|---|
| `Tab` | Siirtyy toiseen paneeliin |
| `Up`, `Down`, `PgUp`, `PgDn`, `Home`, `End` | Siirtävät kohdistinta |
| `Enter` | Siirtyy hakemistoon tai arkistoon, suorittaa ohjelman tai avaa tiedoston |
| `Backspace`, `Ctrl+PgUp` | Siirtyy ylähakemistoon |
| `Ctrl+\` | Siirtyy juurihakemistoon |
| `Ctrl+R` | Lukee hakemiston uudelleen |
| `Alt+Backspace` | Luettelee hakemistot, joissa olet ollut |
| `Alt+=` | Näyttää saman hakemiston toisessa paneelissa |
| `Ctrl+U` | Vaihtaa paneelien paikkaa |

Kirjainten kirjoittaminen kirjoittaa paneelien alla olevalle komentoriville; katso [komentorivi](console.md).

Paneeli lukee hakemistonsa itse uudelleen, kun siinä tapahtuu muutos.

## Näkymät

`Ctrl+Y` selaa paneelin kolmea näkymää:

![Paneeli yksityiskohtaisessa näkymässä: kunkin tiedoston nimi, koko, määritteet ja päiväys sarakkeissa](shots/panel-detailed.svg)

- *Yksinkertainen*: nimet ja koot.
- *Yksityiskohtainen*: nimet sekä koko, määritteet, omistaja ja päiväys sarakkeissa. `Alt+K` valitsee sarakkeet.
- *Luettelo*: pelkät nimet useassa sarakkeessa.

Yksinkertaisessa ja yksityiskohtaisessa näkymässä `Left` ja `Right` vierittävät pitkiä nimiä. Yksityiskohtaisessa näkymässä sarakkeen otsikon napsautus lajittelee sen mukaan, ja toinen napsautus kääntää järjestyksen.

`Ctrl+H` näyttää tai piilottaa piilotiedostot, ja `Alt+I` näyttää tai piilottaa luettelon alla olevat rivit.

## Lajittelu

`Alt+B` valitsee paneelin järjestyksen: nimen, tarkenteen, koon, ajan, määritteiden, omistajan tai tyypin mukaan, kumpaankin suuntaan, tai lajittelematta. Hakemistot luetellaan ennen tiedostoja.

## Tiedostojen merkitseminen

Komennot toimivat merkityillä tiedostoilla tai kohdistimen kohdalla olevalla tiedostolla, jos mitään ei ole merkitty.

| Näppäin | Mitä se tekee |
|---|---|
| `Ins`, tai `Space` komentorivin ollessa tyhjä | Merkitsee tiedoston tai poistaa merkinnän ja siirtyy alas |
| `Gray +` | Merkitsee maskiin täsmäävät tiedostot |
| `Gray -` | Poistaa maskiin täsmäävien tiedostojen merkinnän |
| `Gray *` | Kääntää merkinnät |
| `Ctrl+A` | Merkitsee kaiken |

Hiirellä keskipainike merkitsee tiedoston, ja sillä raahaaminen merkitsee jokaisen ohitetun tiedoston. `Shift` tai `Ctrl` vasemman painikkeen napsautuksen kanssa merkitsee kohdistimesta napsautettuun tiedostoon asti.

Luettelon alla olevat rivit kertovat, kuinka monta tiedostoa on merkitty ja kuinka suuri niiden yhteiskoko on.

## Pikahaku

`Ctrl+S` aloittaa haun nimen mukaan: kirjoita alkukirjaimet, ja kohdistin siirtyy ensimmäiseen nimeen, joka alkaa niillä. Uusi `Ctrl+S` siirtyy seuraavaan. `Esc` lopettaa haun; mikä tahansa muu näppäin lopettaa sen ja tekee tavallisen tehtävänsä, joten `Enter` siirtyy suoraan löytyneeseen hakemistoon.

## Kopiointi leikepöydän kautta

`Ctrl+C` kopioi valinnan ja `Ctrl+X` leikkaa sen; `Ctrl+V` liittää tiedostot toisessa hakemistossa ja kysyy samoin kuin [kopiointi ja siirto](file-operations.md#kopiointi-ja-siirto). `Esc` unohtaa tiedostot. Nämä näppäimet toimivat paneelissa, kun komentorivi on tyhjä.

## Toinen puoli

Puoli, joka ei ole aktiivinen, voi näyttää paneelin paikalla jotain muuta:

| Näppäin | Mitä se näyttää |
|---|---|
| `Ctrl+T` | Hakemistopuun |
| `Ctrl+Q` | Kohdistimen kohdalla olevan tiedoston pikanäkymän |
| `Ctrl+L` | [Tietoja](#tietopaneeli) hakemistosta, levystä ja kohdistimen kohdalla olevasta tiedostosta |

Sama näppäin palauttaa paneelin. `Ctrl+F1` ja `Ctrl+F2` piilottavat vasemman ja oikean puolen, `Ctrl+P` piilottaa puolen, joka ei ole aktiivinen, ja `Alt+Left` ja `Alt+Right` siirtävät puolten välistä jakajaa.

`Alt+F12` vaihtaa Millerin sarakkeisiin: kapeiden sarakkeiden riviin, jossa on yksi sarake kutakin matkan varrella olevaa hakemistoa kohti, sekä esikatselu siitä, mikä on kohdistimen kohdalla.

![Millerin sarakkeet: src-hakemisto, sen sisällä oleva navkit-hakemisto, jossa kohdistin on tiedostossa widget.py, sekä widget.py:n tekstin alku](shots/miller.svg)

## Tietopaneeli

`Ctrl+L` tuo tietoja aktiivisesta paneelista toisen paneelin paikalle, ja uusi `Ctrl+L` palauttaa paneelin. Se seuraa aktiivista paneelia, kun liikut:

![Tietopaneeli: hakemisto ja sen yhteenvedot, kohdistimen kohdalla oleva tiedosto tyyppeineen, kokoineen, aikoineen, määritteineen, omistajineen ja linkkeineen, levyn koko, vapaa tila ja nimi sekä muisti](shots/info-panel.svg)

- hakemiston nimi sekä se, kuinka monta tiedostoa siinä on ja kuinka suuri niiden yhteiskoko on;
- kohdistimen kohdalla oleva tiedosto: sen tyyppi, koko, ajat, määritteet, omistaja, linkkien määrä ja inode. Kuva, ääni, video, PDF ja ohjelma saavat lisää: kuvan koko pikseleinä, pituus, virrat, sivut tai ohjelman tarvitsemat kirjastot. Äänen ja videon tiedot vaativat FFmpegin `ffprobe`-ohjelman;
- tiedostojärjestelmä, jolla hakemisto on: sen koko, vapaa tila sekä laite tai nimi. Palvelimella palvelin ja yhteyden tapa; arkistossa arkisto;
- tietokoneen muisti, se mitä ohjelmat vielä saavat käyttää, ja se mitä Navigator itse vie;
- hakemiston tietotiedosto, `DirInfo` tai `File_ID.DIZ`, jos sellainen on.

Kun tietoja on enemmän kuin mahtuu, `Tab` siirtää näppäimistön siihen, jotta sitä voi vierittää nuolilla sekä näppäimillä `PgUp` ja `PgDn`; myös hiiren rulla vierittää sitä. Asetusten sivu [Tietopaneeli](settings.md#tietopaneeli) valitsee, mitkä rivit näytetään.

## Useampi tiedostonhallinta

`Ctrl+F3` avaa toisen tiedostonhallintaikkunan. Ikkunoiden välillä siirtymisestä katso [Ikkunat](windows.md).

## Tiedostomaskit

Useat valintaikkunat kysyvät tiedostomaskia. Maski on yksi tai useampi kuvio, jotka erotetaan merkillä `;`, ja `*` tarkoittaa mitä tahansa tekstiä ja `?` mitä tahansa yhtä merkkiä. Kuvio, joka alkaa merkillä `-`, sulkee pois sen, mihin se täsmää, ja viimeinen nimeen täsmäävä kuvio ratkaisee: `*;-*.bak` on jokainen tiedosto paitsi varmuuskopiot.

## Paneelin asetukset

`Alt+S` tai *Paneeli > Paneelin asetukset* määrää, miten aktiivinen paneeli luettelee tiedostonsa. Samat valinnat jokaiselle uudelle paneelille ovat [asetusten](settings.md#paneelioletukset) sivulla *Paneelioletukset*.

- *Järjestys* valitsee järjestyksen: nimen, tarkenteen, koon, ajan, määritteiden tai omistajan mukaan, tai lajittelematta. *Käänteinen* kääntää sen ympäri.
- *Hakemiston pituus* laskee kunkin hakemiston koon ja näyttää sen.
- *Nykyinen tiedosto*, *Valitut tiedostot*, *Yhteenvedot* ja *Vapaa tila* valitsevat luettelon alla näytettävät rivit.
- *Tiedostojen korostus* värittää tiedostot tyypin mukaan.
- *Suoritettavat ensin* ja *Arkistot ensin* luettelevat nämä tiedostot ennen muita.
- *Maski* rajoittaa paneelin maskiin täsmääviin tiedostoihin ([maski](#tiedostomaskit)).

## Suodatin

`Alt+Del` tai *Paneeli > Valinta > Tarkennettu suodatin* valitsee, mitkä tiedostot paneeli näyttää niiden tarkenteiden mukaan. Ikkunassa on `*` ja yksi maski jokaista hakemistosta löytyvää tarkennetta kohti.

![Suodatin-ikkuna: yksi maski kutakin hakemiston tarkennetta kohti, kaksi niistä merkittyinä](shots/filter.svg)

- `Space` tai `Ins` merkitsee maskin ja siirtyy seuraavaan. `+` merkitsee kaikki, `-` ei yhtään ja `*` kääntää merkinnät.
- *Näytä* saa paneelin näyttämään merkityt maskit tai kohdistimen kohdalla olevan, jos mitään ei ole merkitty.
- *Piilota* saa paneelin jättämään ne pois.
- *Sulje* sulkee ikkunan. Se pysyy auki toimintojen *Näytä* ja *Piilota* jälkeen, joten voit jatkaa valitsemista.

Valitsemalla `*` kaikki näytetään taas.

## Tiedostojen haku

`Alt+F7` tai *Tiedosto > Etsi* etsii tiedostoja nimen ja sisällön perusteella.

![Tiedostojen haku -ikkuna: tiedostomaski, etsittävä teksti, valinnat ja haun laajuus](shots/find-file.svg)

- *Maski* kertoo, mitä nimiä etsitään. Pelkkä sana ilman merkkiä `*` ja pistettä löytää jokaisen nimen, joka alkaa sillä.
- *Teksti* rajoittaa haun tiedostoihin, jotka sisältävät tekstin. Jätä tyhjäksi, jos haluat hakea pelkän nimen mukaan.

### Valinnat

- *Tarkennettu haku* soveltaa myös painikkeella *Tarkennettu* asetettuja rajoituksia.
- *Kirjainkoko* erottaa tekstissä isot kirjaimet pienistä.
- *Rekursiivinen haku* etsii myös alihakemistoista.
- *Kokonaiset sanat* ohittaa tekstin, joka on osa pidempää sanaa.
- *Säännöllinen lauseke* lukee tekstin säännöllisenä lausekkeena, jota verrataan rivien yli.

### Laajuus

- *Koko levy* etsii koko levyltä, jolla paneeli on.
- *Nykyinen hakemisto* etsii paneelin hakemistosta.
- *Kaikki asemat* etsii jokaiselta levyltä.

### Tulokset

Löydetyt tiedostot luetellaan paneelissa, jonka otsikkona on *Etsi:* ja maski. Voit katsella, muokata, kopioida ja poistaa ne siellä kuten muutkin tiedostot; paneelin alla oleva rivi kertoo, missä hakemistossa kukin on. `Enter` kohdassa `..` palaa hakemistoon, josta haku aloitettiin.

### Tarkennettu haku

Painike *Tarkennettu* asettaa rajoituksia, jotka ovat voimassa, kun *Tarkennettu haku* on valittuna:

- *Päiväys ennen* ja *Päiväys jälkeen* rajaavat tiedostot niiden muuttamisajan mukaan. Päivämäärät kirjoitetaan muodossa vuosi-kuukausi-päivä, esimerkiksi `2026-01-31`.
- *Koko yli* ja *Koko alle* rajaavat ne koon mukaan.
- *Laji* rajaa ne suoritettaviin tiedostoihin, symbolisiin linkkeihin, piilotiedostoihin, vain luettaviin tiedostoihin tai rikkinäisiin linkkeihin.

*Tyhjennä* poistaa jokaisen rajoituksen.

### Korvaaminen tiedostoissa

`Alt+Shift+F7` avaa saman ikkunan yhdellä lisärivillä, *Korvaa*. Se etsii tiedostot samalla tavalla ja korvaa tekstin jokaisessa niistä.

## Luettelotiedoston teko

`Alt+L` tai *Paneeli > Luo luettelotiedosto* kirjoittaa merkittyjen tiedostojen nimet tekstitiedostoon.

![Luettelotiedoston teko -ikkuna: luettelon nimi, toiminto kutakin tiedostoa varten ja kaksi valintaa](shots/make-list.svg)

- *Nimi* on kirjoitettava tiedosto. Jos se on jo olemassa, sinulta kysytään, korvataanko se vai lisätäänkö sen loppuun.
- *Toiminto* muuttaa luettelon, kun se on täytetty, komentosarjaksi: yksi rivi tiedostoa kohti, ja tiedoston nimi asetetaan antamaasi tekstiin. Useita rivejä tiedostoa kohti erotetaan merkillä `;`.
- *Kirjoita polut tiedostoon* kirjoittaa jokaisen tiedoston koko polun, ei pelkkää nimeä.
- *Automaattiset polut* kirjoittaa polun vain tiedostolle, joka ei ole luettelotiedoston omassa hakemistossa.

Toiminnossa nämä merkit tarkoittavat osia kunkin tiedoston nimestä:

| Kirjoitat | Siitä tulee |
|---|---|
| `!` | Nimi ilman tarkennetta |
| `.!` | Tarkenne pisteineen |
| `!\` | Tiedoston hakemisto, joka päättyy merkkiin `/` |
| `!/` | Tiedoston hakemisto ilman loppumerkkiä `/` |
| `!!` | Merkki `!` |

Toimintoon, jossa ei ole mitään näistä, lisätään tiedoston nimi loppuun: `cp` muuttuu muotoon `cp nimi`.

## Ryhmän valinta

`Gray +` merkitsee paneelin tiedostot, jotka täsmäävät [tiedostomaskiin](#tiedostomaskit), ja `Gray -` poistaa niiden merkinnän. Ne ovat myös *Valitse ryhmä* ja *Poista ryhmän valinta* valikossa *Paneeli*.

![Valitse-ikkuna, jossa on tiedostomaski ja valinta Paitsi maski](shots/select-group.svg)

*Paitsi maski* kääntää maskin ympäri: merkitään tai merkintä poistetaan tiedostoilta, joihin se ei täsmää.

## Sarakkeiden asetukset

`Alt+K` tai *Paneeli > Sarakkeiden asetukset* valitsee, mitä yksityiskohtainen näkymä näyttää nimen vieressä: *Koko*, *Määritteet*, *Linkit*, *Omistaja* ja *Päiväys*.

![Sarakkeiden asetukset -ikkuna, jossa Koko ja Päiväys on valittu](shots/columns-setup.svg)

- *OK* näyttää valitut sarakkeet.
- *Lyhyt* näyttää pelkät nimet.
- *Täysi* näyttää kaikki sarakkeet paitsi sarakkeen *Linkit*.

Sarakkeet, joilla uusi paneeli alkaa, ovat asetusten sivulla [Sarakkeet](settings.md#sarakkeet).

## Kaksoiskappaleiden haku

*Paneeli > Etsi kaksoiskappaleet* etsii paneelin hakemiston alta tiedostoja, joilla on sama sisältö, ja luettelee ne paneelissa haun tapaan.

![Etsi kaksoiskappaleet -ikkuna: kuvien tiedostomaski, pienin koko ja valittuna Etsi alihakemistoista](shots/find-duplicates.svg)

- *Maski* valitsee, mitä tiedostoja verrataan.
- *Pienin koko* jättää pienemmät tiedostot pois.
- *Etsi alihakemistoista* etsii myös alla olevista hakemistoista.

Eniten tilaa hukkaavat ryhmät tulevat ensin, ja ryhmän tiedostot pysyvät yhdessä paneelin lajittelusta riippumatta. Mitään ei merkitä: merkitse kopiot, joita et halua, ja poista ne näppäimellä `F8`. Symboliset linkit ohitetaan, eikä saman tiedoston kahta kovaa linkkiä lasketa kaksoiskappaleiksi.

## Komento paneeliin

`Alt+Y` tai *Paneeli > Komento paneeliin* suorittaa komentotulkin komennon paneelin hakemistossa ja luettelee sen tulostamat tiedostot, yksi tiedostonimi riviä kohti, paneelin luettelona. Se on tarkoitettu komennoille, jotka vastaavat kysymykseen "mitkä tiedostot?":

![Komento paneeliin -ikkuna, johon on kirjoitettu git ls-files --modified](shots/panelize.svg)

```sh
git ls-files -m
grep -l TODO *.py
```

Komentorivi, joka alkaa merkillä `|`, tekee saman ilman ikkunaa.

## Hakemistohistoria

`Alt+BkSp` tai *Paneeli > Hakemistohistoria* luettelee hakemistot, joissa paneelit ovat olleet, viimeisin ensin. *Siirry* avaa kohdistimen kohdalla olevan aktiiviseen paneeliin, ja *Poista merkintä* poistaa sen luettelosta.

![Hakemistohistoria-ikkuna: seitsemän hakemistoa, viimeksi käyty ensin, sekä painikkeet Siirry, Poista merkintä ja Peruuta](shots/directory-history.svg)

## Hakemiston muistaminen

*Paneeli > Muista tälle hakemistolle* tallentaa lajittelujärjestyksen, näkymän ja tiedostomaskin, jotka paneelilla on nyt, ja käyttää niitä aina, kun paneeli on kyseisessä hakemistossa. *Myös sen alihakemistoille* näyttää jokaisen sen alla olevan hakemiston samalla tavalla, ellei jollekin ole muistettu omaa asetusta.

*Muistetut hakemistot* näyttää muistetut hakemistot. `Enter` siirtyy yhteen niistä, ja `Del` unohtaa sen.
