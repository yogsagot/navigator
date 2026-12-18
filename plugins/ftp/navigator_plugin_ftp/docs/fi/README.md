# FTP

FTP-laajennus avaa paneeliin FTP- tai FTPS-palvelimen tiedostot: voit selata niitä, katsella ja muokata tiedostoja sekä kopioida niitä sinne ja sieltä `F5`:llä. Se ei tarvitse mitään asennettavaa: FTP on osa Pythonia.

## Palvelimen avaaminen

`Työkalut > Yhteys > FTP...` (tai *FTP* `Alt+F1`/`Alt+F2`-luettelon osassa *Yhteys*) avaa yhteyshallinnan kuten muillakin protokollilla (ohjeen sivu *Yhteydet*), yhdellä lisärivillä:

- *Salaa TLS:llä (FTPS)*: valittuna istunto ja data kulkevat TLS:n yli (`ftps://`); valitsematta tavallinen FTP
  (`ftp://`). Uusi yhteys alkaa valitsemattomana.

Jos *Käyttäjä* jätetään tyhjäksi, kirjaudutaan anonyyminä. Salasana kysytään, kun palvelin sitä vaatii, ja sen voi säilyttää työpöydän avainnipussa.

Komentoriviltä: `nav ftp://user@host/dir` tai `nav ftps://host/`.

## Mikä toimii

Luettelointi, katselu, muokkaus, kopiointi sinne ja sieltä, hakemistojen luominen, uudelleennimeäminen, poistaminen ja oikeuksien muuttaminen toimivat kuten levyllä. Palvelin, joka luettelee tiedostonsa `MLSD`:llä, antaa niiden tarkat ajat; vanhemman palvelimen `LIST` luetaan niin hyvin kuin pystytään. Yhteys, jonka palvelin katkaisee, muodostetaan uudelleen.
