# Säiliöt ja Android

Säiliöt ja Android -laajennus avaa paneeliin käynnissä olevan Docker- tai Podman-säiliön tai Android-puhelimen tai -tabletin tiedostot: voit selata, katsella ja muokata niitä sekä kopioida tiedostoja sinne ja sieltä `F5`:llä. Se avaa sinne myös komentotulkin. Jokainen vaihe ajaa komennon: `docker exec`, `podman exec` tai `adb shell`, joten komennon on oltava asennettuna. Kohta, jonka komento puuttuu, on harmaana, ja sen työkaluvihje kertoo, mitä pitää asentaa.

## Säiliön tai laitteen avaaminen

`Työkalut > Yhteys > Docker-säiliö...`, *Podman-säiliö...* tai *Android-laite (adb)...* (myös `Alt+F1`/`Alt+F2`-luettelon osassa *Yhteys*) avaa yhteyshallinnan kuten muillakin protokollilla. Tallennettujen yhteyksiesi alla se luettelee, mitä siellä nyt on: käynnissä olevat säiliöt ja niiden levykuvat tai liitetyt laitteet ja niiden mallit. Valitse yksi ja paina *Yhdistä*. `Ctrl+R` lukee luettelon uudelleen, ja *Uusi* tallentaa valitun tallennetuksi yhteydeksi.

| Rivi | Mikä se on |
|---|---|
| *Säiliö* | Säiliön nimi tai ID |
| *Käyttäjä* | Kenenä säiliön sisällä ajetaan (`exec -u`). Tyhjä on säiliön oma käyttäjä |
| *Sarjanumero* | Laitteen sarjanumero sellaisena kuin `adb devices` sen luettelee. Verkossa olevalla laitteella mukana on myös portti |
| *Hakemisto* | Mistä paneeli alkaa. Tyhjä on säiliön työhakemisto, tai laitteessa `/sdcard` |

Komentoriviltä: `nav docker://web/srv`, `nav podman://box/` tai `nav adb://R58M123ABC/sdcard/DCIM`.

Laitteessa on oltava USB-virheenkorjaus päällä ja sallittuna tälle tietokoneelle. Laite, joka ei ole vielä sallinut sitä, näkyy luettelossa tilassa *unauthorized*; salli se laitteessa ja yritä uudelleen.

## Mikä toimii

Katselu, muokkaus, kopiointi sinne ja sieltä, hakemistojen luonti, uudelleennimeäminen, poistaminen, määritteet ja linkit toimivat kaikki kuten palvelimella. Säiliö tarvitsee komentotulkin (`sh`) ja tavalliset työkalut (`ls`, `stat`, `cat`), jotta sen tiedostot voidaan lukea; ilman niitä rakennettua säiliötä ei voi avata, minkä Navigator kertoo. Jos säiliö pysähtyy sen ollessa näkyvissä, yhteys suljetaan ja paneeli palaa levylle.

## Komentotulkki siellä

`Työkalut > Etäkomentotulkki > Docker-säiliö...`, *Podman-säiliö...* tai *Android-laite (adb)...* valitsee paikan samassa yhteyshallinnassa ja avaa sinne komentotulkin ikkunaan: `docker exec -it` käyttäjän kirjautumiskomentotulkilla tai `adb shell`, valitussa hakemistossa. Ikkuna sulkeutuu, kun komentotulkki päättyy, ja jää auki, kun itse komento epäonnistui, jotta voit lukea syyn.
