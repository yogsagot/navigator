# Laajennukset

Laajennus on koodia, jonka on kirjoittanut joku muu kuin Navigatorin tekijät ja jonka Navigator lataa käynnistyessään.
Laajennus voi lisätä komentoja, valikkokohtia, ikkunoita, asetuksia, paneelin sarakkeita, yhteyksiä ja
arkistomuotoja, tai kieltäytyä toiminnosta (laajennus voi esimerkiksi estää tiettyjen tiedostojen poistamisen).
Laajennukset eivät ole osa DOS Navigatoria, jossa niitä ei ollut.

**Laajennus toimii sinun oikeuksillasi**: se voi lukea ja muuttaa kaikkea, mitä sinäkin voit. Asenna laajennuksia
luettelosta, jonka laajennukset joku on lukenut, tai ihmisiltä, joihin luotat.

Jokainen laajennuksiin tehty muutos tulee voimaan, kun Navigator seuraavan kerran käynnistyy. Navigator ei koskaan
lataa tai poista laajennusta käynnissä ollessaan.

## Mihin laajennukset lisäävät valikoissa

Laajennukset eivät pidennä Navigatorin valikoita. Peli on kohdassa `≡ > Pelit`, joka tulee kohdan *Peli* tilalle heti,
kun jokin pelilaajennus on asennettu, ja Navigatorin oma peli on ensimmäisenä. Mitä laajennus lisää muuhun valikkoon,
on sen valikon alivalikossa *Laajennukset* (`Työkalut > Laajennukset`, `Levy > Laajennukset`), samoin kuin se, mitä
se lisää hiiren oikean painikkeen valikkoon, on sen valikon alivalikossa *Laajennukset*. Kukin näkyy vain, kun jokin
laajennus on lisännyt siihen jotain.

Toiminto, joka kuului Navigatoriin ennen kuin siitä tuli yksi [Navigatorin omista laajennuksista](#navigatorin-omat-laajennukset), pitää
vanhan paikkansa: *Tiedosto > Projektit*, *Tiedosto > Merkistö > Salaus*, *Muokkaa > Valinnat > Jaettu esikatselu*, *Muokkaa > Kielipalvelimen työkalut*, *Levy > Hakemistojen koot* sekä kohtien
*Työkalut > Yhteys* ja *Työkalut > Etäkomentotulkki* merkinnät.

## Navigatorin omat laajennukset

Navigatorin tekijät kirjoittavat myös nämä laajennukset, mutta ne eivät kuulu Navigatorin paketteihin: asenna
laajennus [luettelosta](#luettelo) tai komennolla `nav plugin install ID`. Asennuksen jälkeen sen käyttöohje näkyy
kohdassa *Laajennukset* ohjeen sisällysluettelon lopussa.

| Laajennus | Mitä se lisää |
|---|---|
| `ftp`, `smb`, `s3`, `rclone` | FTP- ja FTPS-palvelimet, Windows- ja Samba-jaot, Amazon S3:n ja yhteensopivat tallennustilat sekä jokaisen rclonen etäkohteen |
| `containers`, `k8s` | Docker- ja Podman-säiliöt, Android-laitteet adb:n kautta, Kubernetes-podit |
| `documents` | reStructuredText, PDF, EPUB, Word, OpenDocument ja muut näytettyinä sivuna `F3`:lla |
| `encryption` | *Tiedosto > Merkistö > Salaus*, GnuPG:llä tai age:lla |
| `dirsizes` | *Levy > Hakemistojen koot*: mikä vie tilaa hakemiston alla |
| `preview` | *Muokkaa > Valinnat > Jaettu esikatselu*: Näytä Markdown- tai HTML-teksti esitettynä itsensä vieressä |
| `lsp` | *Muokkaa > Kielipalvelimen työkalut*: Avaa teksti kielipalvelimelle, jonka lsp.ini sille nimeää |
| `api` | *Työkalut > Laajennukset > API-asiakas*: HTTP-pyynnöt lähetettyinä ja säilytettyinä Brunon tapaan, ympäristöineen ja historioineen; Postman-, OpenAPI- ja cURL-tuonti |
| `irc` | *Työkalut > Laajennukset > IRC-asiakas*: IRC niin kuin mIRC sitä puhuu, välilehti jokaiselle kanavalle ja yksityiskeskustelulle, lokeineen ja DCC-tiedostonsiirtoineen |
| `projects` | *Tiedosto > Projektit*: kansion puu muokkaimen vieressä, sen tiedostot välilehdillä |
| `processes`, `services` | Prosessiluettelo ja järjestelmän valvonta; järjestelmän palvelut |
| `git`, `vcs` | gitin loki, commitit ja haarat; tilakirjaimet gitille, Mercurialille, Subversionille ja Jujutsulle |

Luettelo sisältää loput: varmuuskopiot, tilannevedokset, holvit, tunnisteet, valokuvat, musiikin, PDF-työkalut,
musiikkisoittimen, cron-työt, verkkojaon, avustajan ja pelejä.

## Laajennukset-ikkuna

`Valinnat > Laajennukset` luettelee jokaisen laajennuksen sekä sen version ja tilan:

| Tila | Mitä se tarkoittaa |
|---|---|
| Käynnissä | Ladattu ja toiminnassa |
| Pois | Poistettu käytöstä; Navigator ei lataa sitä |
| Epäonnistui | Se aiheutti virheen latautuessaan tai käynnistyessään, ja se jätettiin pois. Luettelon alla olevat rivit kertovat ensin syyn; [`Miksi`](#kun-laajennus-epäonnistuu) näyttää koko raportin |
| Ei tälle Navigatorille | Se on kirjoitettu toiselle Navigatorin versiolle tai sen laajennusrajapinnan versiolle, eikä sitä ladata |
| Päällä käynnistyksessä, Pois käynnistyksessä, Poistuu käynnistyksessä, *versio* käynnistyksessä | Muutos, joka odottaa Navigatorin seuraavaa käynnistystä |

Luettelon alla olevat rivit koskevat kohdistimen kohdalla olevaa laajennusta: miksi se epäonnistui tai jätettiin pois,
jos niin kävi, sitten sen kuvaus, luokka ja tunnisteet ja sitten sen alkuperä: Navigatorin asentama, pipillä asennettu
tai hakemisto `plugins/`-hakemistossa `navigator.ini`-tiedoston vieressä.

| Painike | Mitä se tekee |
|---|---|
| Ota käyttöön, Pois käytöstä | Ottaa laajennuksen käyttöön tai poistaa sen käytöstä seuraavasta käynnistyksestä alkaen. Se kirjoitetaan tiedostoon `navigator.ini` kohtaan `[plugins]` |
| Poista | Poistaa Navigatorin asentaman laajennuksen ja kysyy, poistetaanko myös sen asetukset, sen taulut tietokannasta ja sen tiedostot. Pipillä asennettu laajennus poistetaan pipillä; `plugins/`-hakemistossa oleva poistamalla sen hakemisto |
| Asenna | Asentaa laajennuksen tiedostosta tai osoitteesta (katso alla) |
| Luettelo | Avaa [luettelon](#luettelo) |
| Asetukset | Avaa laajennuksen sivun kohdassa `Valinnat > Asetukset`, käynnissä olevalle laajennukselle, jolla sellainen on |
| Miksi | Laajennukselle, joka epäonnistui tai jätettiin pois: [miksi](#kun-laajennus-epäonnistuu), kokonaan |
| Käynnistä nyt | Käynnistää Navigatorin uudelleen ja säilyttää ikkunat työpöydällä, jotta muutokset tulevat voimaan. Se kysyy tallentamattomista teksteistä ja taustatöistä samoin kuin lopetettaessa |
| Sulje | Sulkee ikkunan. Painikkeiden tekemät muutokset säilyvät |

## Kun laajennus epäonnistuu

`Miksi` avaa ikkunan, jossa on syy laajennuksen epäonnistumiseen ja sen alla raportti, jonka Navigator kirjoitti
tiedostoon `errors.log` (tietokantansa viereen), kun laajennus aiheutti virheen tuonnin, rekisteröinnin tai
käynnistyksen aikana: virhe ja koodirivit, joista se tuli, viimeisenä rivinä itse virhe. `Kopioi` vie syyn ja
raportin leikepöydälle lähetettäväksi laajennuksen ylläpitäjälle. Laajennuksella, joka jätettiin pois ennen kuin
mitään sen koodia ajettiin (sen `plugin.toml`-tiedostoa ei voitu lukea, tai se on toiselle Navigatorille), ei ole
raporttia: syy on kaikki, mitä on.

Yleisiä syitä:

| Syy | Mitä tehdä |
|---|---|
| `loading: ModuleNotFoundError: No module named ...` | Laajennus tarvitsee kirjaston, jota ei ole asennettu. Asenna laajennus uudelleen luettelosta, joka asentaa sen tarvitsemat, tai asenna kirjasto |
| `... is not an installed package` | Sisääntulokohta nimeää paketin, jota Python ei löydä: pipillä poistettu laajennus, joka ei poistunut kokonaan. Asenna se uudelleen tai poista se pipillä |
| `... has the id` | Kahdella laajennuksella on sama tunniste; ensin löytynyt ladataan ja toinen jätetään pois |

## Luettelo

`Luettelo` lukee laajennushakemiston, luettelon laajennuksista, jotka Navigatorin ylläpitäjät ovat lukeneet, ja
näyttää ne ruudukossa niin suurena kuin näyttö sallii. Kirjoita kenttään `Etsi` (tai kirjoita suoraan ruudukkoon)
pitääksesi ne laajennukset, joiden nimessä, kuvauksessa tai tunnisteissa on jokainen kirjoitettu sana. `Luokka`
pitää yhden lajin laajennukset: tiedostot ja asemat, katselimet ja asiakirjat, kehitys, järjestelmä, multimedia,
tuottavuus, tekoäly, pelit, tai kaikki. Kukin rivi näyttää:

| Sarake | Mitä se näyttää |
|---|---|
| Tila | *Asennettu*, *Päivitys* (sinun versiotasi uudempi julkaisu on ilmestynyt), *Ei saatavilla* (mikään julkaisu ei sovi tälle Navigatorille, Pythonille tai tietokoneelle), tai ei mitään: ei asennettu |
| Liitännäinen, Nimi | Laajennuksen tunniste ja nimi |
| Luokka | Millainen laajennus se on (riittävän leveällä näytöllä; muuten se näytetään ruudukon alla) |
| Uusin | Sen uusin julkaisu, joka sopii tälle Navigatorille, Pythonille ja tietokoneelle |
| Asennettu | Sinulla oleva versio, jos sellainen on |
| Kuvaus | Mitä se tekee (riittävän leveällä näytöllä; muuten se näytetään ruudukon alla) |

Asennetut laajennukset piirretään luettelon korostusvärillä, päivitykset lihavoituina ja saatavilla olemattomat
himmeinä. Napsauta sarakkeen otsikkoa lajitellaksesi sen mukaan, ja uudelleen kääntääksesi järjestyksen. Ruudukon
yläpuolella oleva rivi laskee luetellut laajennukset, montako on asennettu ja monellako on päivitys. Ruudukon alla on
kohdistimen kohdalla olevan laajennuksen kuvaus, luokka ja tunnisteet sekä se, mitä siitä on asennettu.

Vieressä oleva painike kertoo, mitä se tekee: `Asenna` asentaa uusimman sopivan julkaisun, `Päivitä` korvaa sillä
sinun versiosi, ja siinä lukee `Asennettu` (eikä se tee mitään), kun sinulla on uusin. Rivin kaksoisnapsautus tai
Enter sen kohdalla tekee saman. Luettelo pysyy auki ja sen rivi muuttuu muotoon *Asennettu*, joten voit siirtyä
seuraavaan laajennukseen. Ylhäällä oleva `Päivitä kaikki` päivittää jokaisen laajennuksen, jolla on päivitys, yksi
kerrallaan edistymispalkin alla; `Peruuta` pysähtyy, kun asennettavana oleva laajennus on valmis, ja epäonnistunut
laajennus mainitaan lopussa, kun muut päivitetään silti. Asennettu toimii Navigatorin seuraavasta käynnistyksestä
alkaen: luettelon sulkeminen palaa Laajennukset-ikkunaan, jossa `Käynnistä nyt` hoitaa sen.

Jokainen laajennus ja jokainen kirjasto, jota se tarvitsee, ladataan ja tarkistetaan hakemiston antamaa
tarkistussummaa vasten; poikkeava tiedosto hylätään. Hakemisto on allekirjoitettu, ja Navigator tarkistaa
allekirjoituksen, kun `gpg` on asennettu. Kun luettelon alarivi sanoo, ettei hakemistoa ole varmennettu, Navigator ei
voinut tarkistaa sitä ja luottaa suojattuun yhteyteen ja tarkistussummiin.

## Asentaminen tiedostosta

`Asenna` kysyy laajennuksen wheel-tiedostoa (`.whl`-tiedosto), sen paketin `.zip`-tiedostoa tai jommankumman
`https://`-osoitetta. Kukaan ei ole tarkastanut näin asennettua laajennusta, joten Navigator kysyy ennen asentamista.

## Komentoriviltä

Komento `nav plugin` tekee saman avaamatta Navigatoria:

```
nav plugin list                    jokainen laajennus ja sen tila
nav plugin search WORDS            luettelon laajennukset, joissa on nuo sanat (--category ID: yhtä lajia)
nav plugin install NAME            laajennus luettelosta (NAME==VERSION tietylle julkaisulle)
nav plugin install FILE.whl        laajennus tiedostosta tai https://-osoitteesta, kysymisen jälkeen
nav plugin update                  uudemmat julkaisut siitä, mitä luettelo asensi
nav plugin disable NAME            ja enable
nav plugin remove NAME             --purge poistaa myös sen asetukset, taulut ja tiedostot
nav plugin info NAME               mitä laajennus kertoo itsestään, ja missä se on
```

`nav --no-plugins` käynnistää Navigatorin ilman yhtään laajennusta, mikä auttaa, kun laajennus estää Navigatoria
toimimasta.

## Missä laajennuksia säilytetään

Navigator säilyttää asentamansa laajennukset hakemistossa `~/.local/share/navigator/plugins/` (kohdassa
`$XDG_DATA_HOME`, kun se on asetettu) ja laajennuksen omat tiedostot hakemistossa
`~/.local/share/navigator/plugin-data/`. Navigator ei lataa yhtään laajennusta hakemistosta, jota toinen käyttäjä voi
muuttaa. Laajennuksen ohjesivut luetellaan tämän ohjeen sisällysluettelosivulla kohdassa *Laajennukset*.
