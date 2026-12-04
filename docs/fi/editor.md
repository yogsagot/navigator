# Muokkain

`F4` avaa kohdistimen kohdalla olevan tiedoston muokkaimessa. Jokainen komento on myös *Muokkain*-valikossa, joka on
valikkorivillä muokkaimen ollessa auki.

![Muokkain Python-tiedostolla: teksti väritettynä sekä rivi, sarake, rivinvaihto ja merkistö alareunan kehyksessä](shots/editor.svg)

## Näppäimet

| Näppäin | Mitä tekee |
|---|---|
| `F2` | Tallentaa |
| `Shift+F2` | Tallentaa toisella nimellä |
| `Ctrl+F4` | Sulkee muokkaimen; kysyy ensin, jos tekstiä on muutettu |
| `Alt+Backspace` | Kumoaa |
| `Alt+Shift+Backspace` | Tekee uudelleen |
| `Ctrl+Y` | Poistaa rivin |
| `Ctrl+Backspace` | Poistaa sanan vasemmalta |
| `Ctrl+N` | Lisää rivin |
| `F7`, `Ctrl+F7` | [Etsi ja korvaa](#etsi-ja-korvaa) |
| `Alt+G` | [Siirry riville](#siirry-riville) |
| `Alt+PgUp` | Luettelee aiemmin muokatut tiedostot |

## Tiedoston avaaminen

| Näppäin tai valikon kohta | Mitä avaa |
|---|---|
| `F4` | Kohdistimen kohdalla olevan tiedoston |
| `Alt+F4`, `Ctrl+K`, *Tiedosto > Muokkaa > Vaihtoehtoinen muokkaus* | Kohdistimen kohdalla olevan tiedoston toisessa muokkaimessa: katso alla |
| `Shift+F4`, *Tiedosto > Muokkaa > Muokkaa uutta tiedostoa* | Nimeämäsi tiedoston [tiedostoikkunassa](dialogs.md#tiedoston-valinta). Vielä olematon nimi luodaan tallennettaessa |
| *Tiedosto > Muokkaa > Avaa* | Tiedoston, jonka valitset tiedostoikkunassa, ilman että tiedostonhallintaa tarvitaan. Vielä olematon nimi luodaan tallennettaessa |
| `Alt+PgUp` | Tiedoston aiemmin muokattujen tiedostojen luettelosta |

`F4` käyttää Navigatorin muokkainta ja *Vaihtoehtoinen muokkaus* toista ohjelmaa: sitä, jonka `editors.ini` nimeää
tiedostolle ([tiedostoliitokset](user-menu.md#tiedostoliitokset)), tai muuten luetteloa päätteeseen asennetuista
muokkaimista, kuten `vim` tai `nano`, ja valitsemasi muokkain toimii omassa ikkunassaan. Kun asetusten
[Järjestelmä](settings.md#järjestelmä)-sivulla kohta *Sisäinen muokkain* ei ole valittuna, näppäimet vaihtavat paikkaa:
`F4` ajaa `editors.ini`:n ohjelman tai muuten `$EDITOR`in, ja *Vaihtoehtoinen muokkaus* käyttää Navigatorin
muokkainta. `Ctrl+K` on olemassa siksi, että monet ikkunanhallinnat sulkevat päätteen näppäimellä `Alt+F4`.

`F4` hakemiston kohdalla avaa sen [tiedostomääritteet](file-operations.md#tiedoston-määritteet).

Aiemmin muokattu tiedosto avautuu siitä kohdasta, johon sen jätit.

## Lohkot ja leikepöytä

Merkitse lohko pitämällä `Shift` alhaalla kohdistinta siirtäessäsi tai vetämällä hiirellä.

| Näppäin | Mitä tekee |
|---|---|
| `Ctrl+Ins`, `Ctrl+C` | Kopioi lohkon |
| `Shift+Del`, `Ctrl+X` | Leikkaa lohkon |
| `Shift+Ins`, `Ctrl+V` | Liittää |
| `Ctrl+Del` | Poistaa lohkon |
| `Alt+Shift+I`, `Alt+Shift+O` | Sisentää lohkoa ja poistaa sen sisennyksen |
| `Alt+Shift+U`, `Alt+Shift+L` | Muuttaa lohkon isoiksi, pieniksi kirjaimiksi |
| `Alt+T` | Lajittelee lohkon rivit |
| `Alt+H` | Piilottaa tai näyttää lohkon |

[Kopiointi ja liittäminen](clipboard.md) selittää, mitkä kopiointi- ja liittämisnäppäimet toimivat missäkin
päätteessä.

*Valinnat*-alivalikko vaihtaa tämän ikkunan toimintaa, kuten automaattista sisennystä, rivinumeroita ja syntaksin
korostusta. Sen, millä uusi muokkain alkaa, määrittää asetusten [Muokkain/katselin](settings.md#muokkainkatselin)-sivu.

## Etsi ja korvaa

`F7` etsii tekstiä ja `Ctrl+F7` korvaa sen. `Shift+F7` toistaa viimeisen haun, korvaus mukaan lukien.

Ikkuna avautuu arvauksella siitä, mitä etsit: merkitty teksti, jos se on yhdellä rivillä, muuten kohdistimen
kohdalla oleva sana.

![Muokkaimen Korvaa-ikkuna: etsittävä teksti, uusi teksti, valinnat, suunta, alue ja alkukohta](shots/editor-replace.svg)

- *Teksti* on etsittävä teksti. `Down` rivillä avaa aiempien hakujen historian.
- *Uusi teksti* on korvattaessa se, mikä pannaan sen tilalle.

### Valinnat

- *Kirjainkoko* erottaa isot kirjaimet pienistä.
- *Vain kokonaiset sanat* ohittaa osuman, joka on osa pidempää sanaa.
- *Kysy korvattaessa* kysyy ennen jokaista korvausta: *Kyllä*, *Ei*, *Kaikki* tälle ja jokaiselle seuraavalle tai
  *Peruuta*.

### Mistä etsitään

- *Suunta*: *Eteenpäin* tekstin loppua kohti tai *Taaksepäin* sen alkua kohti.
- *Alue*: *Koko teksti* etsii koko tekstistä, *Valittu teksti* vain merkitystä lohkosta.
- *Alkukohta*: *Koko alue* aloittaa alueen alusta, *Kohdistimesta* kohdistimesta.

### Korvaaminen

*OK* korvaa ensimmäisen osuman. *Korvaa kaikki* korvaa jokaisen ja kertoo, montako korvattiin. Jokaisen korvauksen
voi kumota erikseen.

### Hakupalkki

`Ctrl+F` ja `Ctrl+R` avaavat ikkunan sijaan palkin muokkausikkunan sisään. Se etsii kirjoittaessasi, korostaa
jokaisen osuman näytöllä ja osaa etsiä säännöllisellä lausekkeella.

## Siirry riville

![Siirry riville -ikkuna, jonka rivillä on 120, viimeksi kirjoitettu numero](shots/go-to-line.svg)

`Alt+G` kysyy rivinumeroa ja siirtää kohdistimen sille riville. Rivit lasketaan ykkösestä. Ikkuna avautuu viimeksi
kirjoittamallasi numerolla.

## Reunukset

![Reunukset-ikkuna: vasen marginaali 0, oikea marginaali 72 ja kappaleen sisennys 4](shots/margins.svg)

*Muokkain > Kappale > Reunukset* asettaa kolme lukua, joiden välillä kappaleiden muotoilu toimii. Ne koskevat vain
tätä muokkausikkunaa; alkuarvot tulevat muokkaimen asetuksista.

- *Vas. marginaali* on sarake, josta jokainen rivi alkaa.
- *Oik. marginaali* on viimeinen sarake, jonne rivi saa ulottua.
- *Kappale* on sarake, josta kappaleen ensimmäinen rivi alkaa.

Muotoile kappale merkitsemällä se lohkoksi ja painamalla `Alt+J` tasataksesi molemmat reunat, `Alt+L` asettaaksesi
sen vasempaan reunukseen, `Alt+R` oikeaan tai `Alt+C` keskittääksesi sen. Koko lohkoa käsitellään yhtenä
kappaleena.

## Syntaksin korostus

Muokkain ja katselin värittävät ohjelman, verkkosivun, asetustiedoston ja monen muun tekstin sen mukaan, mitä kukin
osa on. Tiedoston värityksen ratkaisee sen nimi tiedostossa `highlight.ini`, ja skriptillä, jolla ei ole tunnettua
päätettä, sen ensimmäinen rivi, kuten `#!/bin/sh`: *Valinnat > Muokkaa korostustiedostoa* avaa tuon tiedoston
muokkaimessa.

```ini
[*.conf]
lexer = ini

[*.txt]
lexer = none
autowrap = on
right_margin = 72
```

- Jokainen osio on [tiedostomaski](panels.md#tiedostomaskit). Ensimmäinen osio, joka sopii tiedostoon ja nimeää
  `lexer`in, valitsee kielen; tiedoston, jota mikään osio ei ota, Pygments saa arvata.
- `lexer` nimeää kielen siten kuin Pygments sen nimeää (`python3 -m pygments -L lexers` luettelee ne). `none` ei
  väritä mitään; `auto` antaa Pygmentsin arvata nimen ja sisällön perusteella.
- Osio voi asettaa myös noiden tiedostojen muokkaimen valinnat samoilla nimillä kuin ne ovat tiedoston
  `navigator.ini` osiossa `[editor]`: `auto_indent`, `insert_tabs`, `line_numbers`, `soft_wrap`, `autowrap`,
  `right_margin`, `line_ending` ja muita. Kukin otetaan ensimmäisestä sopivasta osiosta, joka sen asettaa.
  Tiedoston omat kommentit luettelevat ne kaikki. Aiemmin muokattu tiedosto säilyttää valinnat, joilla se jätettiin.

Yhtä ikkunaa varten *Muokkain > Tiedostotyyppi* (`Ctrl+Shift+H`) valitsee toisen kielen, ja *Muokkain > Valinnat >
Syntaksin korostus* kytkee värityksen pois ja päälle. Värit ovat teeman.

## Jaettu esikatselu

*Muokkain > Valinnat > Jaettu esikatselu* (`Ctrl+Shift+P` tai `‖` alareunan kehyksessä) näyttää Markdown- tai
HTML-tiedoston piirrettynä tekstin oikealla puolella, kuten `F3`:n [markup-näkymä](viewer.md#mitä-näytetään-erityisellä-tavalla)
sen näyttää, ja pitää sen ajan tasalla kirjoittaessasi. Piirretty puoli seuraa tekstiä: sen ylälaita on se kohta,
jossa tekstin ensimmäinen näytöllä oleva rivi on. Vedä näiden kahden välistä viivaa tehdäksesi kummastakin puolesta
leveämmän; kaksoisnapsautus jakaa ne taas tasan. Kohta on harmaana muilla tiedostoilla. Tiedosto avautuu uudelleen
jakona, johon sen jätit.

![Muokkain Markdown-tiedostolla: teksti vasemmalla ja samat muistiinpanot piirrettyinä oikealla](shots/editor-preview.svg)

## Kielipalvelimet

Kielipalvelin on ohjelma, joka ymmärtää yhtä kieltä -- Pythonia, C:tä, Rustia, Goa, TypeScriptiä ja muita -- ja
kertoo, mikä tekstissä on vialla sitä kirjoitettaessa. Kun *Muokkain > Valinnat > Kielipalvelin* on päällä, muokkain
avaa tekstin tiedostolajinsa palvelimelle, lähettää sille kirjoittamasi ja alleviivaa sen ilmoittamat kohdat. Kun
*Rivinumerot* on päällä, numeron vieressä oleva merkki näyttää rivin tilan: virhe, varoitus tai huomautus.

Palvelin tuntee myös tekstin nimet: missä kukin on määritelty, missä sitä käytetään ja mikä se on.

| Näppäin | Mitä tekee |
|---|---|
| `Alt+Down` | Siirtyy seuraavaan ongelmaan, ympäri ensimmäiseen; sen viesti näkyy ohimennen |
| `Alt+Up` | Siirtyy edelliseen |
| `F12` | Siirtyy kohtaan, jossa kohdistimen kohdalla oleva nimi on määritelty, ja avaa sen tiedoston, jos se on toinen -- projektissa projektin ikkunan välilehdessä; useammat paikat tarjotaan ikkunassa |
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

Valinta on pois päältä uudessa muokkaimessa; *Kielipalvelin* kohdassa *Valinnat > Määritykset > Muokkain/katselin*
kytkee sen päälle jokaiselle. Mikä palvelin ajetaan millekin tiedostolle, määrää `lsp.ini` tiedoston `navigator.ini`
vieressä, jonka avaa *Valinnat > Muokkaa kielipalvelintiedostoa*:

```ini
[*.py;*.pyi]
command = pylsp
language = python
roots = pyproject.toml;setup.py;.git
```

- Jokainen osio on [tiedostomaski](panels.md#tiedostomaskit); ensimmäinen, joka sopii tiedostoon, valitsee palvelimen.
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

## Projektit

![Projekti: sen kansion puu vasemmalla, kaksi tiedostoa välilehdissä ja toisen teksti](shots/project.svg)

*Tiedosto > Projektit > Avaa* valitsee kansion [puusta](trees.md#hakemiston-vaihto) ja avaa sen projektina:
muokkausikkuna, jossa kansion tiedostot ovat puussa vasemmalla ja tekstin yläpuolella on välilehti jokaiselle
avoimelle tiedostolle. Kansio voi olla levyllä tai missä tahansa, minne paneeli yltää, kuten SFTP-palvelimella,
arkistossa tai kontissa; toiselta asemalta oleva tiedosto noudetaan ja viedään takaisin tallennettaessa, kuten `F4`
tekee siellä.

| Näppäin tai hiiri | Mitä tekee |
|---|---|
| `Enter` tai kaksoisnapsautus tiedostolla puussa | Avaa sen välilehdessä tai tuo sen välilehden eteen |
| `Enter` hakemistolla, `+`, `-` | Avaa tai sulkee haaran |
| `Alt+F1` | Siirtyy puun ja tekstin välillä |
| `Ctrl+Tab`, `Ctrl+Shift+Tab` | Seuraava välilehti, edellinen |
| Napsautus välilehteen | Näyttää sen tiedoston |
| Napsautus välilehden `×`-merkkiin | Sulkee sen; kysyy ensin, jos tekstiä on muutettu |
| Välilehden vetäminen | Siirtää sitä nauhalla |
| Oikea napsautus välilehteen | *Sulje*, *Sulje kaikki*, *Sulje muut* |
| Puun ja tekstin välisen viivan vetäminen | Tekee puusta leveämmän tai kapeamman; kaksoisnapsautus palauttaa sen |
| `Ctrl+R`, `Ctrl+H` puussa | Lukee puun uudelleen; näyttää tai piilottaa pistetiedostot |

Jokainen välilehti pitää oman kohdistimensa, lohkonsa, merkkinsä ja kumoamishistoriansa, ja `F2`, haku ja
*Muokkain*-valikko toimivat näytettävällä välilehdellä. `Ctrl+F2` tallentaa jokaisen muutetun välilehden.
Ikkunan sulkeminen kysyy jokaisesta muutetusta tiedostosta vuorollaan.

*Tiedosto > Projektit > Luettelo* luettelee aiemmin avatut projektit, uusin ensin, kuten aiemmin muokattujen
tiedostojen luettelo tekee (`Space` kiinnittää yhden, `Delete` unohtaa sen). Projekti avautuu uudelleen siinä
tilassa, johon sen jätit: sen välilehdet, näytettävä, kunkin tiedoston kohta, puun leveys ja sen avoimet haarat.
Viimeiset viisi avattua projektia luetellaan myös itse *Projektit*-valikon lopussa numeroituina `1`-`5`.
