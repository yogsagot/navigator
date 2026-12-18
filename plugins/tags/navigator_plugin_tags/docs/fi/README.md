# Tunnisteet

Tunnisteliitännäisellä voit lisätä tiedostoille ja hakemistoille tunnisteita omin sanoin (”työ”, ”laskut”, ”luettavaksi”) ja löytää ne myöhemmin tunnisteen perusteella. Tunnisteet ovat samoja, joita KDE:n Dolphin käyttää: ne säilytetään jokaisen tiedoston mukana sen laajennetussa määritteessä `user.xdg.tags`, joten Navigatorissa annettu tunniste näkyy Dolphinissa ja päinvastoin, ja ne kulkevat tiedoston mukana, kun se kopioidaan tai siirretään samanlaiselle levylle.

## Tunnisteiden näkeminen

- Tunnisteellisen nimen perässä on paneeleissa `•`.
- Valintaikkunassa *Sarakkeiden asetukset* (`Alt+K`) on yksityiskohtaista näkymää varten sarake *Tunnisteet*, aluksi pois päältä, joka luettelee kunkin tiedoston tunnisteet.
- `Alt+B` (lajittelujärjestys) sisältää vaihtoehdon *tunnisteiden mukaan*: ensin tunnisteelliset tiedostot tunnisteittain ryhmiteltyinä, viimeisinä tiedostot, joilla ei ole tunnisteita.

## Tunnisteiden lisääminen

Merkitse tiedostot (tai vie kohdistin yhden kohdalle) ja valitse `Työkalut > Laajennukset > Työpöydän tunnisteet > Lisää tunnisteita...` tai paneelin hiiren oikean painikkeen valikosta *Tunnisteet...* (kohdassa *Laajennukset*). Valintaikkuna näyttää tunnisteet, jotka ovat kaikille tiedostoille yhteisiä, pilkuilla erotettuina. Muuta niitä ja paina `Enter`:

- lisäämäsi tunniste lisätään jokaiselle merkitylle tiedostolle;
- poistamasi tunniste poistetaan jokaiselta merkityltä tiedostolta;
- kunkin tiedoston muihin tunnisteisiin ei kosketa.

Rivin tyhjentäminen poistaa yhteiset tunnisteet. Tunniste ei voi sisältää pilkkua.

Tunnisteet kirjoitetaan samoin kuin tiedostomääritteet (`Alt+E`), joten tiedostojasi suojaava liitännäinen voi estää sen, ja *Rootina* tarjotaan, missä sinulta puuttuu oikeus. `Tiedosto > Kumoa` (`Ctrl+Z`) palauttaa tunnisteet ennalleen.

## Etsiminen tunnisteella

`Työkalut > Laajennukset > Työpöydän tunnisteet > Etsi tunnisteella...` kysyy tunnistetta ja luettelee kaikki paneelin hakemiston alla olevat tiedostot ja hakemistot, joilla se on, kirjainkoosta riippumatta (`Red` löytää `red`). Luettelo on hakuluettelo: käsittele tiedostoja kuten missä tahansa paneelissa, ja `..` vie sinut takaisin.

## Missä tunnisteet toimivat

Vain tämän tietokoneen levyllä olevissa tiedostoissa ja vain siellä, missä tiedostojärjestelmä säilyttää laajennettuja määritteitä. Linuxin tavalliset tiedostojärjestelmät säilyttävät (ext4, Btrfs, XFS ja tuoreissa ytimissä tmpfs); FAT- ja exFAT-asemat eivät, eivätkä jotkin verkkojaot. Siellä olevalla tiedostolla ei yksinkertaisesti ole tunnisteita. Ei myöskään arkistoilla eikä etäpaneeleilla.
