# Asetukset

*Valinnat > Asetukset* sisältää kaikki asetukset viidellätoista sivulla. `Ctrl+PgUp` ja `Ctrl+PgDn` vaihtavat sivua;
kohdat *Valinnat > Määritykset* ja *Valinnat > Tiedostonhallinta* avaavat ikkunan omalle sivulleen. Kun hiiri on
hetken asetuksen päällä, näkyy vihje siitä, mitä asetus tekee.

*OK* ottaa muutokset käyttöön heti ja kirjoittaa ne tiedostoon `navigator.ini`. *Peruuta* hylkää ne.

![Asetukset-ikkuna Vahvistukset-sivullaan, sivujen välilehdet yläreunassa](shots/settings.svg)

## Järjestelmä

![Asetukset-ikkuna Järjestelmä-sivullaan: valinnat, väliaikaishakemisto, toiminta odottamattoman virheen sattuessa, jumiraportti ja root-oikeudet](shots/settings-system.svg)

- *Sisäinen muokkain* ja *Sisäinen katselin*: `F4` ja `F3` käyttävät Navigatorin omaa muokkainta ja katselinta. Jos
  asetus on pois päältä, ne ajavat ohjelmat, jotka on nimetty muuttujissa `$EDITOR` ja `$PAGER`.
- *Järjestelmän leikepöytä*: kopioi työpöydän leikepöydälle ja liitä siitä. Jos asetus on pois päältä, Navigator
  pitää omaa leikepöytää.
- *Näytä piilotiedostot*: uusi paneeli näyttää piilotiedostot. `Ctrl+H` vaihtaa yhden paneelin tilaa.
- *Synkronoi kopioinnin jälkeen*: jokainen kopioitu tiedosto kirjoitetaan levylle asti, ennen kuin se lasketaan
  valmiiksi.
- *Sisäinen pääte*: `Ctrl+O` näyttää konsolin Navigatorin sisällä. Jos asetus on pois päältä, koko pääte luovutetaan
  komentotulkille.
- *Komentoikkunat suurennettuina* ja *Komentoikkunat modaalisina*: miten oman ikkunansa saava komento avautuu.
- *Väliaikaishakemisto*: minne väliaikaiset tiedostot menevät. Tyhjä tarkoittaa hakemistoa `$TMPDIR`.
- *Odottamattomat virheet*: odottamaton virhe joko näyttää viestin tietoineen tai lopettaa Navigatorin ja tulostaa
  tiedot.
- *Ilmoita jumista jälkeen*: kuinka monta sekuntia Navigator saa olla vastaamatta, ennen kuin syy kirjoitetaan
  tiedostoon `errors.log`.
- *Root-oikeudet*: miten askel, jolta lupa evättiin, voidaan tehdä uudelleen rootina: komennolla `sudo`, komennolla
  `pkexec` tai ei lainkaan.
- *Root auki joutoaikana*: kuinka monta minuuttia root-oikeudet pysyvät auki viimeisen käytön jälkeen. Katso
  [Työskentely rootina](as-root.md).

## Käynnistys

![Asetukset-ikkuna Käynnistys-sivullaan: käynnistyksen ja lopetuksen valinnat](shots/settings-startup.svg)

- *Käynnistä käyttäjävalikko*: käyttäjävalikko (`F2`) avautuu, kun Navigator käynnistyy.
- *Tyhjennä historia*: historian kohteet, joita ei ole kiinnitetty, poistetaan jokaisella käynnistyksellä.
- *Lopeta tunnin joutoajan jälkeen*: Navigator päättyy, kun tunnin ajan ei ole painettu näppäintä tai napsautettu.
- *Tallenna työpöytä automaattisesti*: ikkunat tallennetaan lopetettaessa ja palautetaan seuraavassa käynnistyksessä.
- *Säilytä hakemisto*: aktiivinen paneeli pitää hakemistonsa komennon jälkeen ja palautetussa työpöydässä.

## Käyttöliittymä

![Asetukset-ikkuna Käyttöliittymä-sivullaan: näytön valinnat, historian koko ja vihjeiden viive sekä kieli, värit, glyfit, merkit, suunta, välilehdet ja ikkunaluettelo](shots/settings-interface.svg)

- *Kello*, *Piilota valikkopalkki*, *Piilota näppäinrivi*: kello valikkopalkissa, valikkopalkki itse `F10`:een asti
  ja alimman rivin näppäinrivi.
- *ESC käyttäjän näytölle*: `Esc` tyhjällä komentorivillä näyttää konsolin seuraavaan näppäimeen asti.
- *Piilota komentorivi* ja *Piilota komentorivi automaattisesti*: piilota komentorivi aina tai silloin, kun se on
  tyhjä.
- *Lohkokursori lisättäessä*: lohkokursori komentorivillä.
- *Muokkaimen sijainti* ja *Katselimen sijainti*: tiedosto avautuu uudelleen siinä ikkunassa ja siinä kohdassa,
  johon se jäi.
- *Muokkaushistoria*, *Katseluhistoria*, *Hakemistohistoria*: pitävät yllä luetteloita, jotka `Alt+PgUp`,
  `Alt+PgDn` ja `Alt+Backspace` näyttävät.
- *Historian koko*: kuinka monta kohdetta kukin historialuettelo säilyttää.
- *Vihjeiden viive (ms)*: kuinka kauan hiiren on oltava paikallaan, ennen kuin vihje näkyy; 0 tarkoittaa, ettei
  vihjettä näytetä.
- *Kieli*: otsikoiden ja viestien kieli.
- *Värit*: kuinka monta väriä päätteelle lähetetään.
- *Glyfit*: mitä merkkejä päätteen fontin oletetaan sisältävän: pelkkä ASCII, Unicode tai Nerd Fontin kuvakkeet.
- *Himmennä ikkunan takana*: valintaikkunan takana oleva maalataan himmeäksi.
- *Merkit*: miten valintaruudut ja valintapainikkeet piirretään.
- *Tekstin suunta*: vasemmalta oikealle, oikealta vasemmalle tai kielen mukaan.
- *Välilehdet*: missä tämä ikkuna näyttää välilehtensä.
- *Ikkunaluettelo*: luetteloidaanko avoimet ikkunat valikkopalkissa, numeroilla vai otsikoineen.

## Vahvistukset

Jokainen ruutu saa Navigatorin kysymään ennen toimintoa: yhden tiedoston poistaminen, usean poistaminen, ei-tyhjän
hakemiston poistaminen, kirjoitussuojattujen tiedostojen poistaminen, kopioinnin nimeämän hakemiston luominen,
vetäminen ja pudottaminen, lopettaminen, tallentaminen muokkaimessa, kirjanmerkin poistaminen ja sellaisen
komentoikkunan sulkeminen, jonka komento on yhä käynnissä.

## Säästäjät

![Asetukset-ikkuna Säästäjät-sivullaan: valitut ja saatavilla olevat näytönsäästäjät sekä aika ennen käynnistymistä](shots/settings-savers.svg)

Näytönsäästäjä ottaa näytön haltuunsa, kun näppäintä ei ole painettu eikä napsautettu tietyn ajan kuluessa.

- *Valitut* vuorottelevat. *Lisää* siirtää yhden luettelosta *Saatavilla*, ja *Poista* ottaa sen pois.
- *Aika* kertoo, kuinka kauan odotetaan, tai *Ei koskaan*.
- *Kutsu hiirellä*: osoittimen siirtäminen oikeaan yläkulmaan käynnistää säästäjän heti; kun osoitin on oikeassa
  alakulmassa, säästäjää ei käynnistetä.

## Maa

![Asetukset-ikkuna Maa-sivullaan: päiväysmuoto, kellonaika, viikon ensimmäinen päivä, kalenteri ja esimerkki](shots/settings-country.svg)

- *Päiväys*: järjestys, jossa päiväykset kirjoitetaan, tai *Oma*, jolloin muoto kirjoitetaan auki *Oma muoto*
  -riville.
- *Aika*: 12 tai 24 tunnin kello.
- *Viikko alkaa*: viikon ensimmäinen päivä kalentereissa.
- *Kalenterijärjestelmä* ja *Kalenterinäkymä*: minkä kalenterin Kalenteri-ikkuna näyttää ja onko se gregoriaanisen
  kalenterin rinnalla.

*Esimerkki* näyttää valitulla tavalla kirjoitetun päiväyksen ja ajan.

## Muokkain/katselin

![Asetukset-ikkuna Muokkain/katselin-sivullaan: muokkaimen ja katselimen valinnat, marginaalit, sarkaimen koko, rivinvaihto ja varamerkistö](shots/settings-editor-viewer.svg)

Millä uusi muokkain- tai katselinikkuna alkaa. Useimmat muokkaimen asetuksista voi vaihtaa yhdelle ikkunalle sen
*Valinnat*-valikosta.

Muokkaimen asetukset:

- *Varmuuskopiot*: tallennus `F2`:lla säilyttää vanhan tiedoston nimellä `NAME.bak`.
- *Backspace poistaa sisennystä*: `Backspace` rivin alun tyhjissä palaa yllä olevan rivin sisennykseen.
- *Automaattiset sulkeet*: kun kirjoitat `(`, `{` tai `[`, myös sen pari kirjoitetaan.
- *Automaattinen sisennys*: `Enter` sisentää uuden rivin kuten sen yläpuolella olevan.
- *Automaattinen rivitys* ja *Tasaus rivityksessä*: oikean marginaalin yli kirjoitettu rivi rivitetään, ja jäljelle
  jäävä rivi levennetään marginaaliin asti.
- *Pystylohkot*: lohkot merkitään sarakkeina.
- *Optimaalinen täyttö*: sarkainkohtaan ulottuvat tyhjät kirjoitetaan sarkaimena.
- *Korosta rivi* ja *Korosta sarake*: kohdistimen rivi ja sarake korostetaan.
- *Pysyvät lohkot*: lohko pysyy merkittynä, kun kohdistin liikkuu. *Ylikirjoita lohkot*, kun edellinen on pois
  päältä: kirjoittaminen ja liittäminen korvaavat lohkon.
- *Lukitse tiedosto*: muokkain pitää tiedostoonsa lukkoa, jonka muut ohjelmat näkevät.
- *Tab-näppäin lisää sarkaimen*: `Tab` lisää sarkainmerkin eikä välilyöntejä.
- *Rivinumerot*: rivit numeroidaan vasemmalle.
- *Kielipalvelin*: uusi muokkain avaa tekstinsä [kielipalvelimelle](editor.md#kielipalvelimet), jonka `lsp.ini`
  sille nimeää. Oletuksena pois päältä, koska se käynnistää ohjelman.
- *Valintapalkki*: alareunan kehys näyttää ikkunan valinnat, ja napsautus vaihtaa yhtä.

Katselimen asetukset: *Hex-tila* avaa tiedostot heksana, *Rivitä rivit* rivittää pitkät rivit, ja *Valintapalkki* on
kuten muokkaimella.

- *Vas. marginaali*, *Oik. marginaali*, *Kappale*: [kappaleen muotoilun](editor.md#reunukset) marginaalit.
- *Sarkaimen koko*: sarkaimen leveys.
- *Rivinvaihto (muokkain)*: rivinvaihto, jonka uusi tiedosto saa.
- *Varamerkistö*: millä merkistöllä muokkain lukee tiedoston, kun se ei ole UTF-8.

## Katselutyypit

![Asetukset-ikkuna Katselutyypit-sivullaan: jokainen tiedostolaji, jonka F3 näyttää erikoisesti, ruutu sen kytkemiseksi ja sen tiedostomaskit](shots/settings-viewer-types.svg)

Mitkä tiedostot `F3` näyttää muuna kuin tekstinään: Markdown, reStructuredText ja HTML sivuna, PDF tekstinään, kuvat
kuvina, CSV ja TSV taulukkona sekä rakenteiset tiedostot (JSON, YAML, TOML, XML) puuna. Jokaisella on ruutu, jolla
sen saa päälle, ja rivi [tiedostomaskeja](panels.md#tiedostomaskit), jotka kertovat, mihin tiedostoihin se koskee.
*SQLite-tietokannat* on maski tiedostoille, jotka avataan tietokantana.

## Tiedostopaneelit

![Asetukset-ikkuna Tiedostopaneelit-sivullaan: paneelien toiminta- ja näyttövalinnat, oikea painike ja hakemiston asetusten muistaminen](shots/settings-file-manager.svg)

Toiminta:

- *Automaattinen hakemiston vaihto*: paneeli seuraa kohdistinta vieressä olevassa puussa.
- *Veto sarakkeista*: tiedostoja voi vetää ulos paneelista hiirellä.
- *Ääni kopioinnin jälkeen*: päätteen kello soi, kun kopiointi päättyy.
- *ENTER avaa arkiston*: `Enter` arkiston kohdalla menee sen sisään kuin hakemistoon.
- *ENTER liittää levykuvat*: `Enter` `.iso`- tai `.img`-tiedoston kohdalla liittää sen ja avaa sen.
- *SPACE vaihtaa valintaa*, *DEL poistaa tiedostot*, *BS - ylähakemistoon*: nämä näppäimet toimivat paneelissa,
  kun komentorivi on tyhjä.
- *←/→-näppäimet*: nuolet, `Home` ja `End` muokkaavat komentoriviä, jolla on tekstiä. Jos asetus on pois päältä,
  ne tekevät niin `Shift`-näppäimen kanssa.
- *Paneelien autopäivitys*: paneeli lukee hakemistonsa uudelleen, kun se muuttuu levyllä.
- *F8 siirtää roskakoriin*: `F8` siirtää tiedostot Roskakoriin sen sijaan, että poistaisi ne.
- *Muut tiedostot työpöydälle*: `Enter` tiedostolla, jolle ei ole asetettu ohjelmaa, avaa sen työpöydän
  sovelluksella.
- *Kohdistin viimeiseen paikkaan*: palaaminen hakemistoon asettaa kohdistimen sinne, mihin se jäi.
- *Millerin sarakeleveys*: sarakkeen leveys Millerin näkymässä.

Näyttö:

- *Sarakkeiden otsikot*: otsikkorivi sarakkeiden yläpuolella.
- *Tietojen jakaja*: viiva luettelon alla olevien yhteenvetojen yläpuolella.
- *Merkintämerkki* ja *Merkki*: merkitty tiedosto merkitään merkillä, ja tämä kertoo, millä.
- *Linkin kohderivi*: paneelin alla oleva rivi näyttää, mihin symbolinen linkki osoittaa.
- *Valintaliput*: alareunan kehys näyttää paneelin valinnat, ja napsautus vaihtaa yhtä.
- *Gitin tila*: git-työpuussa jokaisen tiedoston tila ja haara otsikossa.

*Oikea painike* valitsee, mitä hiiren oikea painike tekee paneelissa: avaa kontekstivalikon tai merkitsee
tiedostoja. *Muista hakemiston asetukset* valitsee, mitkä hakemistot säilyttävät oman lajittelujärjestyksensä,
näkymänsä, sarakkeensa ja tiedostomaskinsa.

## Tietopaneeli

![Asetukset-ikkuna Tietopaneeli-sivullaan: tietopaneelin näyttämät rivit, kaikki valittuina](shots/settings-drive-info.svg)

Mitkä rivit tietopaneeli (`Ctrl+L`) näyttää: hakemiston nimi, sen yhteenvedot, kohdistimen alla oleva tiedosto,
tietovälineen tiedot, taltion koko, vapaa tila ja nimi, koneen muisti sekä hakemiston tietotiedosto.

## Paneelioletukset

![Asetukset-ikkuna Paneelioletukset-sivullaan: lajittelujärjestys, luettelon alla olevat rivit, vasen paneeli ja paneelin tila](shots/settings-panel-defaults.svg)

Miten uuden tiedostonhallinnan paneelit alkavat.

- *Järjestys* ja *Käänteinen*: järjestys, jossa tiedostot luetteloidaan.
- *Hakemiston pituus*: jokaisen hakemiston koko lasketaan ja näytetään.
- *Nykyinen tiedosto*, *Valitut tiedostot*, *Yhteenvedot*, *Vapaa tila*: luettelon alla olevat rivit.
- *Tiedostojen korostus*: tiedostot väritetään tyyppinsä mukaan.
- *Suoritettavat ensin* ja *Arkistot ensin*: nämä tiedostot luetteloidaan ennen muita.
- *Uuden hallinnan vasen paneeli on*: tiedostopaneeli, tietopaneeli, puu tai ei mitään.
- *Tila*: yksinkertainen, yksityiskohtainen tai luettelonäkymä.

## Sarakkeet

![Asetukset-ikkuna Sarakkeet-sivullaan: sarakkeet levylle, tiedostohaulle ja arkistolle](shots/settings-column-defaults.svg)

Mitkä sarakkeet paneeli näyttää yksityiskohtaisessa näkymässään, erikseen kolmenlaisille luetteloille. `Alt+K`
muuttaa niitä yhdelle paneelille; katso [Sarakkeiden asetukset](panels.md#sarakkeiden-asetukset).

- *Levyasema*: hakemisto levyllä tai palvelimella. Sarakkeet ovat *Koko*, *Määritteet*, *Linkit* (kuinka monta
  nimeä tiedostolla on), *Omistaja* ja *Päiväys*.
- *Haku*: luettelo, jolla [Tiedostohaku](panels.md#tiedostojen-haku) täyttää paneelin. Samat sarakkeet.
- *Arkistot*: arkiston sisällä. *Alkup. koko*, *Pakattu koko*, *Suhde* (kuinka paljon se pakattiin), *Määritteet*,
  *Omistaja* ja *Päiväys*.

## Korostus

![Asetukset-ikkuna Korostus-sivullaan: viiden paneelien väritettävän ryhmän tiedostomaskit](shots/settings-highlight-groups.svg)

Viiden ryhmän [tiedostomaskit](panels.md#tiedostomaskit), joiden mukaan paneelit värittävät: *Kuvat*, *Ääni ja video*,
*Asiakirjat*, *Lähdekoodi* ja *Väliaikaiset*. Tiedosto, joka sopii ryhmän maskiin, luetteloidaan ryhmän värillä,
kun *Tiedostojen korostus* on valittuna paneelille. Värit itse ovat teeman omia, ja niitä muutetaan kohdassa
*Valinnat > Värit* ([Värit](customizing.md#värit)).

Nämä ryhmät värittävät nimiä paneeleissa; tiedoston sisällä olevan tekstin värit katselimessa ja muokkaimessa
määritetään tiedostossa `highlight.ini` ([Syntaksinkorostus](editor.md#syntaksin-korostus)).

## Tietoliikenne

![Asetukset-ikkuna Tietoliikenne-sivullaan: yhteyksien ajoitukset, haetut tiedostot, työpöytäintegraatio, ssh-valinnat ja ilmoitukset](shots/settings-remote.svg)

- *Keep-alive joka*: kuinka usein viesti lähetetään palvelinyhteyden pitämiseksi auki.
- *Yhdistäminen odottaa*: kuinka kauan palvelimen vastausta odotetaan.
- *Sulje käyttämätön yhteys*: kuinka kauan käyttämätön yhteys pysyy auki.
- *Etsi muutoksia joka*: kuinka usein palvelimen hakemisto tarkistetaan muutosten varalta.
- *Ohjelman muuttama haettu tiedosto palaa*: lähetetäänkö tällainen tiedosto takaisin: kysyttäessä, aina vai ei
  koskaan.
- *Työpöytäintegraatio*: minkä työpöydän palveluja käytetään taltioille, linkeille ja tiedostojen avaamiseen.
- *Etäkomentotulkin ssh-valinnat*: sanat, jotka lisätään jokaisen etäkomentotulkin `ssh`-komentoon.
- *Ilmoita, kun pitkä toiminto päättyy valvomatta*: miten työpöydälle kerrotaan, että pitkä toiminto on päättynyt,
  kun pääte oli taustalla.

## Työkalut

![Asetukset-ikkuna Työkalut-sivullaan: age-identiteettitiedostot sekä kuinka usein prosessiluettelo, palvelut ja järjestelmänvalvonta lukevat](shots/settings-tools.svg)

- *Age-identiteettitiedostot*: avaintiedostot, joilla `age` purkaa salauksen.
- *Prosessiluettelo lukee joka*, *Palvelut lukevat joka*, *Järj.valvonta lukee joka*: kuinka usein nämä ikkunat
  päivittyvät.
- *Palveluiden hallinta*: minkä palveluhallinnan kanssa Palvelut-ikkuna keskustelee.
- *Lokirivit, jotka F3 näyttää*: kuinka suuren osan palvelun lokista `F3` avaa ensin.
