# Verkkojako

Verkkojakolaajennus lähettää tiedostoja puhelimeen, tablettiin tai toiseen tietokoneeseen samassa verkossa ilman kaapeleita, pilveä tai sovelluksia: Navigator tarjoaa tiedostot väliaikaisella verkkosivulla, ja toinen laite avaa sen skannaamalla QR-koodin.

## Jakaminen

Valitse tiedostot (ja hakemistot) ja valitse `Työkalut > Laajennukset > Web-jako...` tai hiiren oikean painikkeen valikosta *Jaa verkossa...* (kohdassa *Laajennukset*). Avautuu ikkuna, jossa on:

- QR-koodi: skannaa se puhelimen kameralla, niin sivu avautuu;
- osoite, jonka voi kirjoittaa toisen tietokoneen selaimeen (*Kopioi osoite* vie sen leikepöydälle);
- kuinka monta kertaa jotain on ladattu, otsikossa ja osoitteen vieressä.

Sivu luettelee, mitä jaetaan: jokaisen tiedoston ladattavaksi, jokaisen hakemiston sen sisällön zip-tiedostona ja, kun kohteita on useampi kuin yksi, kaiken yhtenä zip-tiedostona. Lopeta jakaminen sulkemalla ikkuna tai painamalla *Lopeta jakaminen*; jakaminen päättyy myös, kun Navigator suljetaan. Voit jatkaa työskentelyä Navigatorissa jakamisen aikana.

## Mitä turvallisuudesta on hyvä tietää

- Osoitteessa on satunnainen koodi. Laite, jolla sitä ei ole – tai jolla on väärä koodi –, saa vastaukseksi *not found*, eikä mitään muuta tarjota koskaan: vain se, minkä valitsit, ei koskaan tietokoneen muita tiedostoja. Jaetussa hakemistossa oleva linkki, joka johtaa sen ulkopuolelle, jätetään pois hakemiston zip-tiedostosta.
- Jako toimii vain lähiverkossa ja kestää vain niin kauan kuin sen ikkuna on auki.
- Sivu on tavallista HTTP:tä, ei HTTPS:ää: kuka tahansa samassa verkossa, joka näkee osoitteen, voisi ladata tiedostot. Käytä sitä verkossa, johon luotat (kotona, ei kahvilan Wi-Fissä).
- Tämän tietokoneen palomuuri voi estää muita laitteita: salli osoitteessa näkyvä portti tai aseta kiinteä portti (alla) ja salli se.

## Tiedostojen vastaanottaminen

Kun `allow_upload` on päällä, sivulla on myös *Send files here* (Lähetä tiedostoja tänne): puhelimesta lähetetyt tiedostot päätyvät paneelin hakemistoon omilla nimillään (numeroituina, jos nimi on varattu), kukin enintään rajan kokoisena. Aluksi pois päältä.

## Asetukset

Tiedostossa `navigator.ini`, osiossa `[plugin_share]`:

| Asetus | Mitä se tekee |
|---|---|
| `allow_upload` | Sivu ottaa vastaan sille lähetettyjä tiedostoja (aluksi pois päältä) |
| `max_upload_mib` | Suurin tiedosto, jonka voi lähettää, MiB:nä (2048) |
| `address` | Osoite, jossa jaetaan; tyhjänä tämän tietokoneen osoite lähiverkossa |
| `port` | Portti; 0 (aluksi) on mikä tahansa vapaa |

QR-koodi tarvitsee Python-paketin `segno`; ilman sitä ikkuna näyttää vain osoitteen.
