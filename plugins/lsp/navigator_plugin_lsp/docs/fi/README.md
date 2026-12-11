# Kielipalvelimet

Kielipalvelin on ohjelma, joka ymmärtää yhtä kieltä -- Pythonia, C:tä, Rustia, Goa, TypeScriptiä ja muita -- ja
kertoo, mikä tekstissä on vialla sitä kirjoitettaessa. Kun *Muokkain > Valinnat > Kielipalvelin* on päällä, muokkain
avaa tekstin tiedostolajinsa palvelimelle, lähettää sille kirjoittamasi ja alleviivaa sen ilmoittamat kohdat. Kun
*Rivinumerot* on päällä, numeron vieressä oleva merkki näyttää rivin tilan: virhe, varoitus tai huomautus.

Palvelin tuntee myös tekstin nimet: missä kukin on määritelty, missä sitä käytetään ja mikä se on.

| Näppäin | Mitä tekee |
|---|---|
| `Alt+Down` | Siirtyy seuraavaan ongelmaan, ympäri ensimmäiseen; sen viesti näkyy ohimennen |
| `Alt+Up` | Siirtyy edelliseen |
| `F12` | Siirtyy kohtaan, jossa kohdistimen kohdalla oleva nimi on määritelty, ja avaa sen tiedoston, jos se on toinen -- projektissa (laajennus *projects*) projektin ikkunan välilehdessä; useammat paikat tarjotaan ikkunassa |
| `Shift+F12` | Jokainen paikka, jossa kohdistimen kohdalla olevaa nimeä käytetään, ikkunassa; valitse yksi siirtyäksesi siihen |
| `Ctrl+Alt+Left` | Palaa kohtaan, josta viimeisin `F12` tai viittaus tehtiin; uudelleen sitä edelliseen |
| `Ctrl+Shift+I` | Mitä palvelin sanoo kohdistimen kohdalla olevasta nimestä -- sen tyyppi, sen ohjeet -- sen vieressä seuraavaan näppäimeen asti |
| `Ctrl+Space` | Nimet, jotka voivat tulla kohdistimeen, ikkunassa sen alla; kirjoittaminen supistaa luetteloa, `Enter` panee valitun aloitetun nimen tilalle. Yksittäinen menee sisään heti |
| `Ctrl+Shift+Space` | Kutsu, jonka sisällä kohdistin on: sen parametrit, kirjoitettava korostettuna |
| `Ctrl+Alt+L` | Asettelee tekstin kuten palvelin: sisennykset, tyhjät ja rivinvaihdot. Jos lohko on merkitty, vain sen rivit, jos palvelin osaa |
| `Shift+F6` | Nimeää uudelleen kohdistimen kohdalla olevan nimen: kysyy uuden nimen ja muuttaa sen kaikkialla, missä sitä käytetään |
| `Alt+Enter` | Mitä palvelin tarjoutuu tekemään tässä -- korjaamaan kohdistimen kohdalla olevan ongelman, siistimään tuonnit -- ikkunassa; valitse yksi tehdäksesi sen |

Se, mitä nämä muuttavat, muutetaan muokkaimessa, ei koskaan suoraan levyllä: tiedosto, johon muutos yltää ja joka ei
ole auki, avataan omaan ikkunaansa, teksti muutettuna ja tallentamatta, jotta voit katsoa sen ja tallentaa -- tai
kumota sen siellä, yksi askel jokaista tiedostoa kohti. Täydennys, joka tarvitsee tuonnin, tuo sen myös, samassa
kumoamisaskeleessa.

Osa tulee itsestään kirjoittaessasi: `.`:n jälkeen nimien ikkuna avautuu, ja `(`:n jälkeen kutsun parametrit
näkyvät kohdistimen vieressä ja seuraavat sinua paikasta toiseen, kun kirjoitat pilkkuja -- mitkä merkit tämän
tekevät, on palvelimen valinta.

Kaikki ovat kohdassa *Muokkain > Kielipalvelin* ja, tekstissä oikealla napsautuksella, kohdassa *Kielipalvelimen
työkalut*, johon kuuluu *Ongelmat* (`Ctrl+Alt+P`), joka luettelee jokaisen tekstin ongelman ikkunassa, josta
valita yksi. Hiiren pysäyttäminen alleviivatun sanan päälle näyttää myös sen viestin. `Ctrl+Shift+I` ja
`Ctrl+Shift+Space` tavoittavat Navigatorin vain päätteessä, joka puhuu kitty-näppäimistöprotokollaa; muualla käytä
valikkoa.

Valinta on pois päältä uudessa muokkaimessa; *Kielipalvelin* kohdassa *Valinnat > Asetukset > Kielipalvelin*
kytkee sen päälle jokaiselle. Mikä palvelin ajetaan millekin tiedostolle, määrää `lsp.ini` tiedoston `navigator.ini`
vieressä, jonka avaa *Valinnat > Muokkaa kielipalvelintiedostoa*:

```ini
[*.py;*.pyi]
command = pylsp
language = python
roots = pyproject.toml;setup.py;.git
```

- Jokainen osio on [tiedostomaski](../panels.md#tiedostomaskit); ensimmäinen, joka sopii tiedostoon, valitsee palvelimen.
- `command` on palvelimen komentorivi. Tyhjä tai `none` tarkoittaa, ettei näille tiedostoille ole palvelinta.
- `language` on kielen nimi siten kuin palvelimet sen tuntevat.
- `roots` nimeää tiedostot tai kansiot, jotka merkitsevät projektin ylintä kansiota ja joita etsitään tiedoston
  kansiosta ylöspäin. Palvelin käynnistetään kerran jokaista projektia kohti, ja kaikki sen tiedostot jakavat sen;
  se pysäytetään minuutin kuluttua viimeisen tiedoston sulkemisesta.

Tiedostossa luetellaan tavalliset palvelimet: `pylsp`, `clangd`, `rust-analyzer`, `gopls`,
`typescript-language-server`, `bash-language-server`, `lua-language-server` ja `jdtls`. Ne eivät kuulu
Navigatoriin: asenna haluamasi. Asentamattomasta kerrotaan kerran, kun tiedosto ensimmäisen kerran pyytää sitä.
Vain levyllä olevat tiedostot avataan palvelimelle; etäasemalla tai arkistossa oleva tiedosto muokataan kuten
ennenkin.
