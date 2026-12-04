# Muut paikat kuin levy

Paneeli voi näyttää muutakin kuin levysi hakemistot. Missä tahansa se onkin, tiedostoja katsellaan, muokataan, kopioidaan ja poistetaan samalla tavalla.

## Arkistot

`Enter` arkistossa, kuten zip- tai tar-tiedostossa, siirtyy sen sisään kuin hakemistoon. Kopioi tiedostoja sieltä pois tai sinne näppäimellä `F5`. [Arkistot](archives.md) kertoo luomisesta ja purkamisesta.

## Palvelimet, säiliöt ja laitteet

*Työkalut > Yhteys* avaa paneelin toiseen koneeseen tai palveluun. Jokainen kohta pitää luetteloa tekemistäsi yhteyksistä, jotta voit yhdistää uudelleen; [Yhteydet](connections.md) kuvaa sen ikkunan.

| Kohta | Mihin se ulottuu |
|---|---|
| *SSH (SFTP)*, `Alt+F11` | Palvelimeen SSH:n kautta |
| *FTP* | FTP- tai FTPS-palvelimeen |
| *SMB* | Windows-jakoon |
| *S3* | S3:n tai yhteensopivan palvelun säilöön |
| *Docker-säiliö*, *Podman-säiliö* | Käynnissä olevan säiliön tiedostoihin |
| *Android-laite* | Puhelimeen tai tablettiin `adb`:n kautta |
| *rclone-etäkohde* | Mihin tahansa `rclone`ssa määritettyyn etäkohteeseen, kuten Google Driveen tai Dropboxiin |
| *GVfs/KIO-yhteys* | Mihin tahansa, mihin työpöytä yltää, kuten puhelimeen MTP:llä tai WebDAV-palvelimeen |

Kohta on harmaana, kun sen tarvitsemaa ohjelmaa ei ole asennettu; sen vihje nimeää ohjelman.

Voit myös kirjoittaa osoitteen, kun hakemistoa kysytään, esimerkiksi `sftp://user@host/dir` tai `smb://host/share`.

*Työkalut > Etäkomentotulkki* avaa komentotulkin palvelimelle, säiliöön tai laitteeseen. *Työkalut > Katkaise yhteys*, `Alt+H`, sulkee yhteyden; paneeli, joka näytti sitä, palaa levylle.

## Taltiot

*Levy > Taltiot* luettelee levyt ja irrotettavat tallennusvälineet sekä liittää, irrottaa ja poistaa ne asemasta.

![Taltiot-ikkuna: kolme taltiota tyyppeineen, täyttöasteineen sekä vapaine tiloineen ja kokoineen](shots/volumes.svg)

### Levykuvat

`Enter` levykuvassa, `.iso`- tai `.img`-tiedostossa, tai *Levy > Liitä levykuva*, kun kohdistin on sellaisen kohdalla, liittää sen vain luettavana ja avaa sen paneeliin. *Levy > Irrota levykuva*, kuvan sisällä tai sen kohdalla, irrottaa sen jälleen ja vie kuvan sisällä olleet paneelit takaisin kuvatiedostoon. Tämä vaatii udisks2:n, jota useimmat työpöydät ajavat; asetusten sivun [Tiedostopaneelit](settings.md#tiedostopaneelit) valinta *ENTER liittää levykuvat* poistaa `Enter`in osuuden käytöstä.

## Roskakori

![Roskakori paneelissa: hakemisto ja neljä poistettua tiedostoa sekä se, mistä kohdistimen kohdalla oleva tuli ja milloin se poistettiin](shots/trash.svg)

`F8` siirtää levyn tiedostot Roskakoriin poistamisen sijaan, kun asetusten sivulla [Tiedostopaneelit](settings.md#tiedostopaneelit) on valittuna *F8 siirtää roskakoriin*. [Poisto](file-operations.md#poisto)-ikkunassa on silloin valittuna *Siirrä roskakoriin*; poista valinta, jos haluat poistaa tiedostot lopullisesti. [Kumoaminen](file-operations.md#kumoaminen), `Ctrl+Z`, peruu viimeisimmän siirron Roskakoriin.

*Levy > Roskakori* tai kaksoisnapsautus roskakorin kuvaan näyttää Roskakorin tiedostot aktiivisessa paneelissa. Paneelin alla oleva rivi kertoo, mistä kohdistimen kohdalla oleva tiedosto tuli ja milloin se poistettiin.

- *Tiedosto > Palauta roskakorista* palauttaa valitut tiedostot sinne, mistä ne tulivat.
- `F8` siellä poistaa ne lopullisesti.
- `F5` kopioi ne ulos, kuten mistä tahansa hakemistosta.

*Levy > Tyhjennä roskakori* poistaa kaiken Roskakorista lopullisesti kysyttyään ensin.

## Kirjanmerkit

`Alt+F1` ja `Alt+F2` avaavat luettelon kirjanmerkityistä hakemistoista vasemmalle ja oikealle paneelille, ja `Alt+C` aktiiviselle. [Kirjanmerkit](bookmarks.md) kertoo luettelon näppäimet.
