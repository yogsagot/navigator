# API-asiakas

![Pyyntö API-asiakkaassa: metodi ja URL, ympäristö, pyynnön sivut ja takaisin tullut JSON](shots/api-request.svg)

API-asiakas lähettää HTTP-pyyntöjä ja näyttää, mitä takaisin tulee, kuten Postman ja Bruno. Pyynnöt se säilyttää
samoin kuin Bruno: **kokoelma** on kansio, jossa on tiedosto `bruno.json`, ja jokainen pyyntö on siinä
`.bru`-tekstitiedosto, joten kokoelmaa voi selata paneelissa, pitää gitissä ja avata myös Brunossa.

`Enter` `.bru`-tiedoston kohdalla avaa pyynnön sen ikkunaan. Muu löytyy kohdasta *Työkalut > Laajennukset >
API-asiakas*:

| Kohta | Mitä se tekee |
|---|---|
| *Uusi pyyntö...* | Pyyntö paneelin hakemistoon, nimi kysytään ruudussa. Hakemistosta, joka ei kuulu mihinkään kokoelmaan, tehdään kokoelma |
| *Tuo cURL...* | Liitetty `curl`-komento avattuna uutena pyyntönä |
| *Tuo Postman...* | Postman-kokoelma (v2.1) kokoelmaksi uuteen kansioon paneelin hakemistossa |
| *Tuo OpenAPI...* | OpenAPI 3 -dokumentti (JSON tai YAML) kokoelmaksi: pyyntö kullekin operaatiolle, kansio kullekin tagille, ympäristö kullekin palvelimelle |
| *Ympäristöt...* | Sen kokoelman ympäristöt, jossa paneeli on |
| *Historia...* | Mitä on lähetetty, uusin ensin |

## Pyyntöikkuna

Ylimmällä rivillä ovat metodi, URL ja *Lähetä*; sen alla olevalla rivillä **ympäristö**, josta pyynnön
`{{variables}}` täytetään. Niiden alla ovat pyynnön sivut:

- *Parametrit*: kyselyosa. Se seuraa URL:ää, ja URL seuraa sitä.
- *Otsakkeet*: pyynnön omat otsakkeet. Sen kansioiden ja kokoelman otsakkeet (`folder.bru`, `collection.bru`)
  lisätään lähetettäessä, ja pyynnön omat voittavat.
- *Runko*: sen laji -- ei mitään, JSON, teksti, XML, URL-koodattu lomake tai multipart-lomake -- ja sen teksti
  muokkaimessa tai sen kentät. Multipart-kenttä, jonka arvo on `@file(path)`, lähettää sen tiedoston.
- *Todennus*: ei mitään, *inherit* (kansion tai kokoelman), Basic, Bearer, API-avain otsakkeessa tai kyselyosassa,
  tai OAuth2-asiakastunnukset, joiden tunniste haetaan kerran ja säilytetään, kunnes se vanhenee.
- *Muuttujat*: pyynnön omat muuttujat.

Rivejä sisältävällä sivulla `Ins` lisää rivin, `Enter` muokkaa sitä, `Del` poistaa sen ja `Space` vaihtaa sen
lähetettävän ja säilytettävän mutta lähettämättömän välillä, kuten luettelon vieressä olevat painikkeet.

Sivujen alla on se, mitä tuli takaisin: tila, kauanko siihen meni ja koko, sitten runko -- JSON sisennettynä ja
väritettynä, Markdown ja HTML niin kuin `F3` ne näyttää -- ja otsakkeet. Muuttuja, jota mikään ei aseta, mainitaan
ympäristön vieressä ja lähetetään sellaisenaan.

| Näppäin | Mitä se tekee |
|---|---|
| `Ctrl+Enter` | Lähettää pyynnön. *Pyyntö > Keskeytä* pysäyttää sen |
| `F2` | Tallentaa pyynnön sen `.bru`-tiedostoon. Koskaan tallentamaton pyyntö kysyy nimeä |
| `F3` | Vastauksen runko katselinikkunassa |
| `Shift+F3` | JSON-runko `F3`:n datapuuna |
| `Shift+F2` | Tallentaa vastauksen rungon tiedostoon |

*Pyyntö > Kopioi cURL-muodossa* vie pyynnön leikepöydälle `curl`-komentona, muuttujat täytettyinä ja todennus
lisättynä. Tallennus säilyttää myös sen, mitä ikkuna ei näytä: Brunossa tehty kokoelma säilyttää skriptinsä ja
testinsä, joita API-asiakas ei suorita.

## Muuttujat ja ympäristöt

`{{name}}` URL:ssä, otsakkeessa, kentässä tai rungossa täytetään pyyntöä lähetettäessä ensimmäisestä näistä, joka
sen asettaa: pyynnön omat muuttujat, sen kansioiden (lähin ensin), valittu ympäristö ja sitten kokoelman omat.
`{{process.env.NAME}}` lukee `bruno.json`-tiedoston vieressä olevan `.env`-tiedoston ja sitten Navigatorin oman
ympäristön.

*Ympäristöt...* luettelee kokoelman ympäristöt (`environments/NAME.bru`) ja kunkin muuttujat. *Salainen*-merkitty
muuttuja säilyttää arvonsa työpöydän avainnipussa, ei koskaan tiedostossa: tiedosto vain nimeää sen, joten kokoelman
voi jakaa ilman sen salasanoja ja tunnisteita. Ilman avainnippua kirjoita salaisuuden arvo `.env`-tiedostoon samalla
nimellä.

## Historia

Jokainen lähetetty pyyntö säilytetään yhdessä sen kanssa, mitä se sai takaisin. *Historia...* luettelee ne; suodatin
jättää rivit, joissa on siihen kirjoitettu teksti. `Enter` avaa pyynnön sellaisena kuin se lähetettiin,
tallentamattomana ja vastaus näkyvissä; `F3` näyttää vastauksen; `Del` poistaa merkinnän. *Tyhjennä historia* kohdan
*Valinnat > Asetukset* sivulla *Käynnistys* tyhjentää sen jokaisella käynnistyksellä, kuten myös Navigatorin omat
historiat.

## Paneeleissa

Sarake *Metodi*, kun se on valittu ikkunassa *Sarakkeiden asetukset*, näyttää kunkin pyynnön metodin sen nimen
vieressä. Oikea napsautus `.bru`-tiedostossa tarjoaa kohdat *Avaa API-asiakkaassa* ja *Kopioi cURL-muodossa* --
pyynnön sellaisena kuin se on kirjoitettu.

## Asetukset

*Valinnat > Asetukset > API-asiakas* sisältää aikakatkaisun, seurataanko uudelleenohjauksia ja tarkistetaanko
varmenteet, suurimman luettavan vastauksen rungon, kuinka monta pyyntöä historia säilyttää ja avaako `Enter`
`.bru`-tiedoston kohdalla sen täällä. Laajennus tarvitsee `httpx`:n; ilman sitä mitään ei lähetetä, ja pyyntöikkuna
kertoo, mitä asentaa.
