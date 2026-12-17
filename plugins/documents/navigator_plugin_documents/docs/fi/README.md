# Asiakirjat

documents-laajennuksen avulla F3 lukee kirjoja, toimisto-asiakirjoja, muistikirjoja, reStructuredTextiä ja PDF:iä. Ne
avautuvat katselimen *Merkintänäkymä*-tilaan HTML-sivun tapaan aseteltuina: otsikot, kappaleet, luettelot,
laatikkomerkeillä piirretyt taulukot ja linkit, joita voi seurata. `Shift+F3` tai `Katsele > Merkintänäkymä` palaa
tiedoston omiin tavuihin.

| Tiedostot | Mitä näytetään |
|---|---|
| `.epub` | EPUB-kirja: sen nimi ja sitten jokainen luku lukujärjestyksessä |
| `.docx`, `.docm`, `.dotx`, `.dotm` | Word-asiakirja: otsikot, numeroidut ja luettelomerkein merkityt luettelot, taulukot, lihavointi ja kursiivi, linkit ja sitten ala- ja loppuviitteet |
| `.odt`, `.ott` | OpenDocument-teksti: otsikot, luettelot, taulukot, linkit ja sitten huomautukset |
| `.ods`, `.ots` | OpenDocument-laskentataulukko: kukin taulukko otsikkona ja taulukkona siitä, mitä sen solut näyttävät, enintään 2000 riviä ja 256 saraketta |
| `.odp`, `.otp` | OpenDocument-esitys: kukin dia otsikkona ja tekstinään |
| `.fb2`, `.fb2.zip` | FictionBook-kirja: nimi, tekijät, tiivistelmä ja sitten sen luvut, runot ja mottot |
| `.ipynb` | Jupyter-muistikirja: sen Markdown-solut, kukin koodisolu ytimen kielen mukaan väritettynä, ja se, mitä solu tulosti |
| `.rst`, `.rest` | reStructuredText-sivu: osiot, luettelot, taulukot, literaalilohkot ja linkit, docutilsin lukemana |
| `.pdf` | PDF:n teksti sivu kerrallaan, pypdf:n lukemana. Kuvat jätetään pois, eikä `F7` löydä PDF:n tekstiä, joka on pakattu tiedoston sisään |

Sitä, minkä tekstinkäsittelyohjelma asettelee – fontteja, sivunvaihtoja, kuvia, palstoja –, ei näytetä; kuva näkyy
kuvauksenaan hakasulkeissa, jos sillä on sellainen. Enintään 64 MiB:n tiedosto avautuu; vain sen teksti luetaan.

Tiedosto, joka ei ole sitä, mitä sen nimi sanoo, tai joka on vioittunut, avautuu sivuna, joka kertoo syyn. Samoin
asiakirja, joka on salattu, tai sellainen, jonka osat purkautuisivat paljon suuremmiksi kuin tiedosto sisältää.

## Asetukset

*Valinnat > Asetukset > Asiakirjat* määrää, esittääkö F3 reStructuredTextin ja PDF:n ja mitkä tiedostonimet kumpikin
ottaa, `;`-merkillä erotettuina maskeina. Pois päältä kytketty muoto avautuu tiedoston omana tekstinä. Muutokset ovat
voimassa seuraavasta tiedostosta, jonka F3 avaa.
