# Yhteydet

Miten paneeli viedään palvelimelle ja miten käyttämäsi yhteydet säilytetään. Se, mitä kukin paikkatyyppi on, ja muut
tavat tavoittaa sellainen, on kuvattu sivulla [Muut paikat kuin levy](drives.md).

## Yhteyshallinta

Jokainen *Työkalut > Yhteys* -valikon kohta, kuten *SSH (SFTP)* (`Alt+F11`), avaa vasemmalla kyseiselle protokollalle
tallennetut yhteydet ja oikealla yhden yhteyden rivit.

![SSH-yhteys-ikkuna: kolme tallennettua yhteyttä vasemmalla, ensimmäisen nimi, isäntä, käyttäjä, portti ja hakemisto oikealla](shots/link-manager.svg)

- Ikkuna avautuu tyhjin rivein. Täytä ne ja paina *Yhdistä*, kun haluat yhteyden, jota ei säilytetä.
- Valitse yhteys kohdasta *Tallennetut*, jolloin se tulee riveille. Kaksoisnapsautus yhdistää siihen.
- *Uusi* tekee tallennetun yhteyden nimellä, jonka voit kirjoittaa päälle. *Tallenna* säilyttää tekemäsi muutokset;
  muutettu yhteys on merkitty `*`:lla, ja siitä poistuttaessa kysytään, tallennetaanko. *Poisto* poistaa yhteyden.
- *Yhdistä* lähettää aktiivisen paneelin sinne. Valikosta *Työkalut > Etäkomentotulkki* se avaa sen sijaan
  komentotulkin ikkunassa.

Rivit ovat [yhteyden](#yhteys) rivejä. Kukin muistaa, mitä sillä oli aiemmin; `Down` rivillä avaa sen
historian.

SSH-hallinnassa on kolme lisäpainiketta:

- *ssh-valinnat* välitetään komennolle `ssh`, kun etäkomentotulkki avataan.
- *Ohjaukset* määrittää yhteyden [porttiohjaukset](#porttiohjaukset).
- *Kopioi avain* asettaa yhden julkisista avaimistasi palvelimelle, jotta myöhemmät yhteydet eivät tarvitse
  salasanaa.

rclone-hallinnan *Määritä* suorittaa komennon `rclone config` etäkohteiden määrittämiseksi.

## Yhteys

![Täytetty SSH-yhteys-ikkuna: isäntä, käyttäjä, portti, hakemisto ja nimi sekä valinta Tallenna yhteysluetteloon](shots/connect.svg)

| Rivi | Mikä se on |
|---|---|
| *Isäntä* | Palvelimen nimi tai osoite. SSH:lla käy `Host`-nimi tiedostosta `~/.ssh/config`, ja tiedoston sisältö täyttää tyhjäksi jätetyn käyttäjän ja portin |
| *Käyttäjä* | Käyttäjä, jona yhdistetään |
| *Portti* | Portti, kun se ei ole protokollan tavallinen |
| *Hakemisto* | Mistä paneeli alkaa palvelimella |
| *Nimi* | Nimi, jolla yhteys säilytetään |

Rivit vaihtelevat hieman protokollittain: FTP-yhteydessä on *Salaa TLS:llä*, joka tekee siitä FTPS:n, ja
GVfs/KIO-paikalla on vain *Nimi* ja *URI*.

*Tallenna yhteysluetteloon* tallentaa yhteyden nimellään, jotta siihen voi yhdistää uudelleen yhdellä vaiheella.

## Salasanat ja salalauseet

Palvelimen salasana tai yksityisen avaimen salalause kysytään, kun yhteys sellaista tarvitsee. *Tallenna
avainnippuun* muistaa sen työpöydän avainnipussa, jolloin sitä ei kysytä uudelleen. Se näytetään vain siellä, missä
on avainnippu, johon se voidaan tallentaa.

## Tuntematon isäntäavain

Kun yhdistät SSH-palvelimeen ensimmäisen kerran, sen isäntäavainta ei ole tiedostossa `~/.ssh/known_hosts`, ja sinulta
kysytään, jatketaanko, kuten `ssh` kysyy.

![Tuntematon SSH-isäntä -kysymys: isäntä, sen avaintyyppi ja sormenjälki sekä painikkeet Hyväksy, Tallenna ja Peruuta](shots/host-key.svg)

- *Hyväksy* luottaa avaimeen vain tälle yhteydelle.
- *Tallenna* kirjoittaa sen lisäksi tiedostoon `~/.ssh/known_hosts`, jotta sitä ei kysytä uudelleen.
- *Peruuta* ei yhdistä.

Vertaa näytettyä sormenjälkeä sormenjälkeen, jonka olet saanut palvelimen ylläpitäjältä, ennen hyväksymistä.

## Porttiohjaukset

*Ohjaukset* SSH-hallinnassa luettelee yhteyden porttiohjaukset. *Lisää*, *Muokkaa* ja *Poisto* muuttavat luetteloa,
joka säilytetään yhteyden mukana, kun tallennat sen.

![Porttiohjaukset-ikkuna: kaksi paikallista ohjausta, yksi etä- ja yksi dynaaminen SOCKS-ohjaus sekä Lisää, Muokkaa ja Poisto](shots/port-forwards.svg)

| Laji | Mitä se tekee |
|---|---|
| *Paikallinen (-L)* | Tämän koneen portti johtaa kohteeseen, joka tavoitetaan palvelimelta |
| *Etä (-R)* | Palvelimen portti johtaa kohteeseen, joka tavoitetaan tältä koneelta |
| *Dynaaminen, SOCKS (-D)* | Tämän koneen portti on SOCKS-välityspalvelin palvelimen kautta |

*Kuunteluosoite* ja *Kuunteluportti* ovat pää, joka odottaa yhteyksiä, ja *Kohdepalvelin* ja *Kohdeportti* se,
minne ne lähetetään. Dynaamisella ohjauksella ei ole kohdetta.

## Tallennetut yhteydet

*Työkalut > Tallennetut yhteydet* luettelee kaikkien protokollien tallennetut yhteydet yhdessä ikkunassa. *Yhdistä*
avaa kohdistimen alla olevan, *Muokkaa* muuttaa sitä, *Lisää* tekee uuden ja *Poisto* poistaa sen. Muutokset
säilytetään, kun poistut painikkeella *OK*.

![Tallennetut yhteydet -ikkuna: viisi yhteyttä SFTP:n, FTP:n, SMB:n ja S3:n yli, kullakin nimi, protokolla ja palvelin](shots/saved-links.svg)

*Työkalut > Katkaise yhteys*, `Alt+H`, sulkee yhteyden; paneeli, joka näytti sitä, palaa levylle.
