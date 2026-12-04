# Tiedostotoiminnot

Kopiointi, siirto, linkitys, jakaminen ja koodaus kohdistuvat valintaan: aktiivisen paneelin merkittyihin
tiedostoihin tai kohdistimen alla olevaan tiedostoon, kun mitään ei ole merkitty. Useimmat toiminnot ehdottavat
tuloksen sijoituspaikaksi toisen paneelin hakemistoa.

## Kopiointi ja siirto

`F5` kopioi valinnan ja `F6` nimeää sen uudelleen tai siirtää sen. Molemmat avaavat saman valintaikkunan: rivin,
johon kirjoitetaan kohde, kopiointitavat ja neljä valintaa.

![Kopiointi-ikkuna: minne kopioidaan, mitä tehdään jo olemassa oleville tiedostoille ja neljä valintaa](shots/copy.svg)

### Minne

Rivillä oleva teksti ratkaisee, mitä tapahtuu:

| Kirjoitat | Merkitys |
|---|---|
| Hakemisto, joka on olemassa, tai nimi, joka päättyy merkkiin `/` | Tiedostot menevät tähän hakemistoon |
| Nimi, jossa on `*` tai `?` | Jokainen tiedosto nimetään maskin mukaan sinne, minne se on menossa |
| Mikä tahansa muu nimi, kun valittuna on yksi tiedosto | Tiedoston uusi nimi |
| Mikä tahansa muu nimi, kun valittuna on useita tiedostoja | Hakemisto, joka luodaan ja johon kopioidaan |

Maskia sovelletaan nimeen ja tarkenteeseen erikseen: `*.bak` antaa jokaiselle tiedostolle tarkenteen `bak`.
Maski ilman pistettä kattaa koko nimen, joten `*` säilyttää jokaisen nimen sellaisenaan.

`F10` tai painike *Puu* valitsee hakemiston puusta. `Down` rivillä avaa historian paikoista, joihin olet aiemmin
kopioinut.

### Mitä tehdään jo olemassa oleville tiedostoille

| Tapa | Mitä se tekee |
|---|---|
| *Korvaa kaikki olemassa olevat* | Korvaa ne kysymättä |
| *Liitä kaikkien loppuun* | Lisää kunkin tiedoston jo olemassa olevan tiedoston loppuun |
| *Kysy ennen korvausta* | Kysyy jokaisesta erikseen. Vastauksen voi määrätä koskemaan kaikkia muita |
| *Ohita kaikki olemassa olevat* | Jättää ne rauhaan ja kopioi muut |
| *Päivitä vanhat tiedostot* | Korvaa tiedoston vain, jos kopioitava on uudempi |

Kun kysytään, *Nimeä uudelleen* antaa kopiolle toisen nimen.

### Valinnat

- *Tarkista vapaa tila* pysäyttää toiminnon ennen kopiointia, jos kohteessa on liian vähän tilaa.
- *Säilytä määritteet* säilyttää kopioiden oikeudet, omistajan ja ajat. Se, mitä ei voitu säilyttää, ilmoitetaan;
  itse kopiointi onnistuu silti.
- *Seuraa linkkejä* kopioi sen, mihin linkki osoittaa, ei itse linkkiä.
- *Poista lähteet* poistaa alkuperäiset kopioinnin jälkeen, jolloin kopioinnista tulee siirto.

Tapa ja valinnat muistetaan, kunnes poistut Navigatorista.

### Toiminnon aikana

Edistymisikkuna näyttää nopeuden ja jäljellä olevan ajan. *Tausta* lähettää kopioinnin taustalle, jotta voit jatkaa
työskentelyä: valikkoriville ilmestyy prosenttiluku, ja sen napsauttaminen tuo ikkunan takaisin. Jos kopioinnilla on
kysymys sen ollessa taustalla, prosenttiluvun viereen tulee `?` ja kopiointi odottaa sinua. *Pysäytä* kysyy ennen
kopioinnin hylkäämistä.

Kopioitujen tiedostojen merkinnät poistuvat; ohitettujen tiedostojen merkinnät säilyvät.

`Ctrl+Z` perumisessa kopiointi otetaan takaisin; katso [Kumoaminen](#kumoaminen).

## Hakemiston luonti

`F7` luo hakemiston aktiiviseen paneeliin. Kirjoita polku, kuten `a/b/c`, jos haluat luoda kaikki välissä olevat
hakemistot, tai useita nimiä merkillä `;` erotettuina, jos haluat luoda useita.

![Hakemiston luonti -ikkuna, jossa on rivi nimelle](shots/make-directory.svg)

## Pikanimeäminen

`Shift+F6` tai *Tiedosto > Nimeämistyökalut > Pikanimeäminen* kysyy kohdistimen alla olevan tiedoston uutta nimeä
pienessä ruudussa. Se nimeää yhden tiedoston paikallaan; jos haluat siirtää tiedoston tai nimetä useita maskin
mukaan, käytä `F6`:ta.

## Joukkonimeäminen

`Alt+A` tai *Tiedosto > Nimeämistyökalut > Joukkonimeäminen* nimeää merkityt tiedostot yhden kuvion mukaan. Alaosan
luettelo näyttää jokaisen uuden nimen ennen kuin mitään tehdään, ja sen alla oleva rivi kertoo, mikä on vialla, kun
nimeä ei voi käyttää: tyhjä nimi, nimi, jossa on `/`, kaksi samannimiksi tulevaa tiedostoa tai jo varattu nimi.

![Joukkonimeäminen-ikkuna: maskit, etsintä ja korvaus, valinnat, laskuri sekä vanhojen ja uusien nimien luettelo](shots/multi-rename.svg)

Uusi nimi muodostetaan kolmessa vaiheessa.

**Maskit.** *Nimen maski* muodostaa nimen ja *Tarkenteen maski* tarkenteen. Teksti otetaan sellaisenaan, ja
hakasulkeissa oleva paikkamerkki korvataan:

| Paikkamerkki | Tarkoittaa |
|---|---|
| `[N]` | Vanha nimi ilman tarkennetta |
| `[N3]` | Sen kolmas merkki |
| `[N2-5]` | Sen toinen–viides merkki |
| `[N2-]` | Toisesta merkistä alkaen |
| `[N2,4]` | Neljä merkkiä toisesta alkaen |
| `[N-3-]` | Kolme viimeistä merkkiä |
| `[E]` | Vanha tarkenne, rajattuna samoilla tavoilla |
| `[P]` | Sen hakemiston nimi, jossa tiedosto on, rajattuna samoilla tavoilla |
| `[C]` | Laskuri, joka muodostuu asetuksista *Laskuri*, *Askel* ja *Numerot* |
| `[C10+5:3]` | Laskuri, joka alkaa luvusta 10, kasvaa viidellä ja jossa on kolme numeroa: 010, 015, 020 |
| `[Y]` `[M]` `[D]` `[h]` `[m]` `[s]` | Tiedoston muokkauspäivä ja -aika |
| `[[]` `[]]` | Merkit `[` ja `]` |

Tyhjä tarkenteen maski jättää nimen ilman pistettä.

**Etsintä ja korvaus.** *Etsi* ja *Korvaa* toimivat koko nimelle, jonka maskit muodostivat.

- *Säännöllinen lauseke* käsittelee etsittävän tekstin säännöllisenä lausekkeena; korvauksessa voi silloin käyttää
  merkintää `\1` ryhmästä.
- *Kirjainkoko* erottaa isot ja pienet kirjaimet.
- *Vain ensimmäinen osuma* korvaa jokaisessa nimessä yhden osuman, ei kaikkia.

**Kirjainkoko.** *Muuttamaton*, *pienet*, *ISOT*, *Sanat Isolla* tai *Vain ensimmäinen*.

*Siivoa nimet* korjaa nimet ennen näitä kolmea vaihetta: tavut, jotka eivät ole UTF-8:aa, luetaan valitsemassasi
*Koodisivu*ssa, ohjausmerkit muuttuvat merkiksi `_`, ja saman hakemiston nimet, jotka eroavat vain kirjainkoon
osalta, numeroidaan.

Tiedosto, jonka nimi ei muutu, jätetään rauhaan. Nimet, jotka vaihtavat paikkaa tiedostojen kesken, `a` nimeksi
`b` ja `b` nimeksi `a`, nimetään oikein.

### Nimet, jotka kaipaavat siivousta

*Tiedosto > Nimeämistyökalut > Valitse huonot nimet* merkitsee paneelista jokaisen tiedoston, jonka nimen
*Siivoa nimet* muuttaisi: nimi, joka ei ole kelvollista UTF-8:aa, nimi hajotetussa Unicode-muodossa, nimi, jossa on
ohjausmerkki, sekä nimet, jotka eroavat toisesta vain isojen kirjainten osalta. `Alt+A` valinnan *Siivoa nimet* ollessa
ruksattuna nimeää ne sitten uudelleen.

## Poisto

`F8` tai `Del` tyhjällä komentorivillä poistaa valinnan kysyttyään ensin. `Shift+F8`, `Shift+Del` tai *Tiedosto >
Poista yksi tiedosto* poistaa kohdistimen alla olevan tiedoston riippumatta siitä, mitä on merkitty.

![Poisto-ikkuna kysymässä, poistetaanko tiedosto, ja valinta Rekursiivinen poisto](shots/erase.svg)

- *Rekursiivinen poisto* poistaa hakemistot kaikkine sisältöineen kysymättä jokaisesta erikseen.
- *Siirrä roskakoriin* näytetään, kun [Roskakori](drives.md#roskakori) on käytössä. Ilman ruksia tiedostot poistetaan
  lopullisesti.

Ilman valintaa *Rekursiivinen poisto* sinulta kysytään hakemistosta, joka ei ole tyhjä, ja tiedostoista, joihin sinulla
ei ole kirjoitusoikeutta; jokaiseen kysymykseen voi vastata kaikkien muiden puolesta. Se, mitä ylipäätään kysytään,
määritetään asetusten sivulla [Vahvistukset](settings.md#vahvistukset).

Pitkän poiston voi lähettää taustalle, kuten kopioinninkin.

## Kumoaminen

`Ctrl+Z` tai *Tiedosto > Kumoa tiedostotoiminto* kumoaa viimeisimmän tiedostotoiminnon ja uudelleen painettuna sitä
edellisen, enintään viisikymmentä. Se kertoo, mitä se aikoo tehdä, ja kysyy ensin.

| Toiminto | Mitä Kumoa tekee |
|---|---|
| Kopiointi, `F5` tai liittäminen | Poistaa kopioinnin tekemät tiedostot, mutta vain ne, joihin mikään ei ole sen jälkeen koskenut: levyllä roskakoriin, muualla lopullisesti |
| Siirto, `F6` tai leikkaus ja liittäminen | Siirtää tiedostot takaisin |
| Uudelleennimeäminen, `F6`, `Alt+F6`, `Shift+F6` tai `Alt+A` | Palauttaa vanhat nimet |
| Poistaminen [Roskakoriin](drives.md#roskakori) | Palauttaa tiedostot Roskakorista |
| `F7`:n uusi hakemisto | Poistaa sen, jos se on yhä tyhjä |

Tiedosto, jonka kopiointi tai siirto korvasi, on poissa lopullisesti, ja kysymys kertoo, kuinka monta niitä oli.
Lopullista poistoa, määritteiden muutoksia ja linkkejä ei voi kumota, eikä myöskään kopiointia tai siirtoa arkistoon
tai arkistosta. Toimintojen luettelo säilyy, kunnes Navigator suljetaan, ja se on yhteinen kaikille
tiedostonhallinnan ikkunoille. Kun komentorivillä on tekstiä, `Ctrl+Z` jää komentorivin käyttöön.

## Tiedoston määritteet

`Alt+E` muuttaa valinnan määritteitä. Vain muuttamasi otetaan käyttöön, joten muilta osin toisistaan eroavat
tiedostot säilyttävät erojensa. *Rekursiivi* ottaa muutoksen käyttöön myös kaikelle hakemistojen sisällä.

![Tiedoston määritteet -ikkuna Tila-sivulla: oikeusbitit, oktaalitila, käyttäjä, ryhmä ja päiväys](shots/file-attributes.svg)

- *Tila* sisältää oikeudet: ruudukon, jossa on luku-, kirjoitus- ja suoritusoikeus omistajalle, ryhmälle ja muille,
  sama oktaalilukuna, omistajan ja ryhmän sekä päiväyksen ja ajan. Ruudukossa `R`, `W` ja `X` ruksaavat kokonaisen
  rivin.
- *ACL* luettelee tilan lisäksi olevat käyttöoikeusluettelon merkinnät sekä lisää, muokkaa ja poistaa niitä.
- *Xattrs* luettelee laajennetut määritteet.
- *Liput* sisältää tiedostojärjestelmän liput, kuten muuttumattoman ja vain lisäävän.

Ruutu, jossa on `?`, tarkoittaa, että tiedostot eroavat siinä; jätä se rauhaan, jos haluat säilyttää jokaisen
tiedoston sellaisenaan.

### ACL-merkinnät

*Lisää* ja *Muokkaa* *ACL*-sivulla avaavat yhden merkinnän. *Tyyppi* kertoo, onko kyseessä käyttäjä vai ryhmä, *Nimi*
valitsee, kumpi, ja *Oikeudet* ovat *Luku*, *Kirjoita* ja *Suoritus*. *Oletus, uusille tiedostoille* tekee siitä
hakemiston oletusmerkinnän: hakemiston sisälle luotavat kohteet perivät sen.

### Laajennetut määritteet

*Lisää* ja *Muokkaa* *Xattrs*-sivulla avaavat yhden määritteen, sen *Nimen* ja *Arvon*. Arvo on tekstiä, tai `0x`
ja perään heksadesimaalinumeroita, tai `0s` ja perään base64. Arvon ympärillä olevat lainausmerkit pitävät sen
tekstinä.

## Linkit

`Shift+F5` tekee linkkejä valintaan nimeämääsi hakemistoon.

![Luo linkki -ikkuna: minne linkki tulee, symbolinen vai kova, ja valinta Suhteellinen linkki](shots/links.svg)

- *Symbolinen linkki* tekee pienen tiedoston, joka sisältää alkuperäisen polun. Se voi osoittaa hakemistoon ja
  toiselle levylle.
- *Kova linkki* antaa tiedostolle toisen nimen. Se toimii vain tiedostoille ja vain samassa tiedostojärjestelmässä.
- *Suhteellinen linkki* kirjoittaa polun suhteessa linkkiin, jolloin linkin ja alkuperäisen voi siirtää yhdessä.
  Se koskee vain symbolisia linkkejä.

*Tiedosto > Linkit* tarjoaa enemmän: sen muokkaamisen, mihin linkki osoittaa, linkkien tekemisen suhteellisiksi tai
absoluuttisiksi, rikkinäisten linkkien merkitsemisen ja jokaisen nimen näyttämisen, joka kovalla linkillä
yhdistetyllä tiedostolla on.

### Linkkien kohteen muuttaminen

*Tiedosto > Linkit > Muokkaa linkin kohdetta* muuttaa valittuja symbolisia linkkejä.

- Kun valittuna on yksi linkki, rivillä on sen kohde muokattavaksi. *Suhteellinen linkki* kirjoittaa uuden kohteen
  suhteessa linkkiin.
- Kun valittuna on useita, *Etsi* ja *Korvaa* muuttavat jokaisen kohteen samaa osaa, mitä siirretty puu tarvitsee.

*Tee suhteelliseksi* ja *Tee absoluuttiseksi* kirjoittavat jokaisen valitun linkin kohteen toisin päin siten, että
se osoittaa samaan tiedostoon. *Valitse rikkinäiset linkit* merkitsee paneelista jokaisen linkin, joka osoittaa
tyhjään: ne, jotka luettelossa on merkitty `!`:lla, kun kuvakkeita ei näytetä.

### Tiedoston jokainen nimi

Tiedostolla, jolla on kovia linkkejä, on useita nimiä, ehkä eri hakemistoissa. *Tiedosto > Linkit > Näytä kovat
linkit* etsii jokaisen nimen, joka kohdistimen alla olevalla tiedostolla on sen tiedostojärjestelmässä, ja luettelee
ne paneelissa, kuten [Tiedostojen haku](panels.md#tiedostojen-haku) luettelee löytämänsä; `Enter` kohdassa `..` palaa
takaisin. Hakemistot, joita et saa lukea, ohitetaan, joten nimiä voi löytyä vähemmän kuin tiedostolla on.
Yksityiskohtaisen näkymän sarake *Linkit* näyttää, kuinka monta nimeä tiedostolla on.

## Jakaminen ja yhdistäminen

*Tiedosto > Jaa/yhdistä* toimii kohdistimen alla olevalle tiedostolle, ja tiedoston nimi ratkaisee, kumpi näistä
kahdesta tehdään.

### Jakaminen

Mikä tahansa tavallinen tiedosto jaetaan osiin, joiden nimet ovat `NIMI.001`, `NIMI.002` ja niin edelleen, nimeämääsi
hakemistoon.

![Jaa tiedosto -ikkuna: minne osat menevät, osan koko ja valinta tarkistussummatiedostolle](shots/split.svg)

- *Osan koko* on kunkin osan koko: tavujen määrä tai luku, jonka perässä on `K`, `M` tai `G`, kuten `100M` tai
  `1.44M`.
- *Kirjoita tarkistussummatiedosto (.crc)* kirjoittaa lisäksi tiedoston `NIMI.crc`, joka sisältää tiedoston nimen,
  koon ja tarkistussumman. Sen avulla yhdistetty tiedosto voidaan tarkistaa.

Tiedostoa, joka ei ole suurempi kuin yksi osa, ei jaeta. Total Commander, Double Commander ja 7-Zip osaavat yhdistää
nämä osat.

### Yhdistäminen

Osalla (`NIMI.001`) tai joukon tiedostolla `NIMI.crc` komento kokoaa tiedoston takaisin nimeämääsi hakemistoon. Se
lukee osat järjestyksessä, kunnes jokin puuttuu. `.crc`-tiedoston kanssa se tarkistaa myös tuloksen; jos
tarkistussumma ei täsmää, tiedosto säilytetään ja siitä ilmoitetaan.

## UU-koodaus ja -purku

UU-koodaus muuttaa minkä tahansa tiedoston pelkäksi tekstiksi, jonka voi lähettää sinne, missä vain teksti on sallittu.

### Koodaus

`Ctrl+F7` koodaa kohdistimen alla olevan tiedoston tiedostoksi `NIMI.uue`. Suuri tiedosto kirjoitetaan osioina, yksi
tiedosto kutakin kohden.

![UU-koodaus-ikkuna: kirjoitettava tiedosto, etuliitteet, tarkistustaso, rivejä osiossa ja rivinvaihdot](shots/uu-encode.svg)

- *Etuliitteet* lisäävät rivejä ennen dataa: tiedoston päiväyksen ja ajan, käytetyn merkkitaulukon sekä tilastoja.
- *Tarkistustaso* lisää tarkistussummia, jotta vaurio voidaan havaita purettaessa: ei mitään, koko tiedostosta,
  jokaisesta osiosta, jokaisesta rivistä tai 64-bittinen.
- *Rivejä osiossa* kertoo, kuinka monta datariviä menee yhteen osioon.
- *Kohteen muoto* valitsee, miten rivit päättyvät: kuten DOSissa vai kuten UNIXissa.

### Purku

`Ctrl+F8` purkaa kohdistimen alla olevan tiedoston nimeämääsi hakemistoon. Yksi tiedosto voi sisältää useita
koodattuja tiedostoja ja niiden osioita missä järjestyksessä tahansa.

- *Tarkista olemassa olevat* kysyy ennen jo olemassa olevan tiedoston korvaamista.
- *Näytä virheet* näyttää jokaisen datasta löytyneen virheen.
- *Säilytä vioittuneet* kirjoittaa tiedoston, vaikka sen data olisi vaurioitunut.

## Tarkistussummat

Tarkistussummaluettelo sisältää jokaisen tiedoston tiivisteen, jotta tiedostoista voidaan myöhemmin tarkistaa, ovatko
ne vaurioituneet tai muuttuneet.

![Tarkistussummien laskenta -ikkuna: viisi algoritmia, yksi luettelo tai luettelo kullekin tiedostolle sekä luettelon nimi](shots/checksums.svg)

*Tiedosto > Merkistö > Tarkistussummat > Laske* laskee tiivisteet merkityille tiedostoille ja kaikelle merkityn
hakemiston sisällä.

- *Algoritmi* on *MD5*, *SHA-1*, *SHA-256*, *SHA-512* tai *BLAKE2b*.
- *Yksi luettelo kaikille* kirjoittaa yhden luettelon, jonka nimi annetaan rivillä *Luettelo*. *Jokaiselle oma
  luettelo* kirjoittaa luettelon jokaisen tiedoston viereen.

*Tarkista* lukee merkityt luettelot tai kohdistimen alla olevan luettelon, laskee niiden mainitsemien tiedostojen
tiivisteet uudelleen ja ilmoittaa, kuinka monta täsmäsi. Tiedostot, jotka eivät täsmänneet tai puuttuvat, luetellaan
kohdassa *Ongelmat*.

Luettelot ovat samoja, joita `md5sum`, `sha256sum` ja niiden sukulaiset kirjoittavat ja tarkistavat, joten kumpi
tahansa osapuoli voi tarkistaa toisen luettelon. Luettelon algoritmi selviää sen nimestä, kuten `.sha256sum`,
`.sha256` tai `SHA256SUMS`, ja muuten tiivisteiden pituudesta.

## Salaus

*Tiedosto > Merkistö > Salaus* salaa ja purkaa tiedostoja GnuPG:llä (`gpg`) tai ohjelmalla `age`. Ohjelma, jota ei
ole asennettu, näkyy harmaana.

![Tiedostojen salaus -ikkuna: ohjelma, salalause tai vastaanottajien avaimet ja kaksi valintaa](shots/encryption.svg)

*Salaa* toimii merkityille tiedostoille ja kaikelle merkityn hakemiston sisällä. Jokainen tiedosto kirjoitetaan
itsensä viereen nimellä `NIMI.gpg` tai `NIMI.age`.

- *Ohjelma* on *GnuPG (gpg)* tai *age*.
- *Salaa kenelle* on *Salalause*, kirjoitettuna kahdesti, tai *Vastaanottajien avaimet*. Vastaanottajat erotetaan
  välilyönneillä: gpg:lle avaintunnisteet tai sormenjäljet, age:lle avaimet tai avaintiedostot. *Avaimet...* valitsee
  gpg:n avaimista.
- *ASCII armor* kirjoittaa salatut tiedostot tekstinä; gpg nimeää ne `NIMI.asc`.
- *Poista alkuperäiset* poistaa jokaisen tiedoston, kun sen salattu kopio on kirjoitettu.

*Pura salaus* toimii merkityille salatuille tiedostoille tai kohdistimen alla olevalle ja kirjoittaa kunkin takaisin
itsensä viereen nimellä ilman päätettä. Salalause kysytään vain, kun tiedosto tarvitsee sellaisen, ja kerran kaikille.

## Tekstin muunto

*Tiedosto > Merkistö > Muunna teksti* kirjoittaa merkityt tekstitiedostot tai kohdistimen alla olevan uudelleen
toisella merkistöllä tai toisilla rivinvaihdoilla. Jokainen tiedosto muutetaan paikallaan.

![Tekstitiedostojen muunto -ikkuna: merkistö, jolla kirjoitetaan, miten muut tiedostot luetaan, ja rivinvaihdot](shots/convert-text.svg)

- *Merkistö* on merkistö, jolla tiedostot kirjoitetaan.
- *Lue muu kuin UTF-8* on merkistö, joka oletetaan tiedostolle, joka ei ole UTF-8:aa eikä sisällä tavujärjestysmerkkiä.
  Jos mitään ei ole valittu, sellainen tiedosto jätetään rauhaan.
- *Rivinvaihdot*: *Säilytä jokaisen rivin*, *LF (Unix)*, *CRLF (DOS, Windows)* tai *CR (klassinen Mac)*.
- *Säilytä ajat* antaa jokaiselle uudelleen kirjoitetulle tiedostolle sen aiemman ajan.

Tiedosto, joka näyttää binääriseltä, tiedosto, jonka tekstiä valittu merkistö ei voi kirjoittaa, ja hyvin suuri
tiedosto jätetään rauhaan, ja syy kerrotaan. Tiedostoa, joka tulisi muuttumattomana, ei kirjoiteta.

## Avaa ohjelmalla

*Tiedosto > Avaa ohjelmalla* avaa kohdistimen alla olevan tiedoston jossakin työpöydän sovelluksessa, joka valitaan
sen tyyppiä käsittelevien sovellusten luettelosta, tavallisin ensin.

- *Muut sovellukset* luettelee kaikki muut asennetut sovellukset.
- *Aseta oletukseksi* valitsee sovelluksen, jossa tyyppi avautuu tästä lähtien, eikä avaa mitään.
- *Komento...* kysyy oman komentorivisi. `!.!` siinä tarkoittaa tiedostoa; ilman sitä tiedoston nimi tulee
  loppuun. Komento suoritetaan konsolissa, ja jokainen tarkenne pitää historiaa käytetyistä komennoista.

Se vaatii työpöydän `gio`:n tai KDE:n työkalut; katso *Työpöytäintegraatio* asetusten sivulta
[Tietoliikenne](settings.md#tietoliikenne). Palvelimella oleva tiedosto haetaan ensin. Sovelluksen tekemiä muutoksia
ei lähetetä takaisin; *Komento...*:n tekemät muutokset lähetetään, kun komento päättyy.

`Enter` tiedostolla, jota mikään `extensions.ini`:n merkintä ei käsittele, avaa sen myös työpöydän sovelluksessa,
kun *Muut tiedostot työpöydälle* on ruksattuna sivulla [Tiedostopaneelit](settings.md#tiedostopaneelit).

## Tulostus

`Ctrl+F9` tai *Tiedosto > Tulosta* tulostaa valitut tiedostot kysyttyään ensin. Ne menevät järjestelmän
tulostimelle komennolla `lp`, tai `lpr`, jos `lp`:tä ei ole; ne tulostavat `$PRINTER`-tulostimelle tai oletustulostimelle.
Hakemistot ohitetaan, ja jokaisen tiedoston merkintä poistetaan, kun se on mennyt tulostimelle. Muokkain tulostaa
tekstinsä `F8`:lla.
