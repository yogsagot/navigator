# rclone

rclone-laajennus avaa paneeliin minkä tahansa etäkohteen, jonka `rclone` tuntee – Google Drive, OneDrive, Dropbox, Box, pCloud, Mega, Backblaze B2, WebDAV-palvelin ja noin seitsemänkymmentä muuta: voit selata niitä, katsella ja muokata tiedostoja sekä kopioida niitä sinne ja sieltä `F5`:llä. Se tarvitsee `rclone`-komennon; ilman sitä sen kohta on harmaana.

## Etäkohteen avaaminen

`Työkalut > Yhteys > rclone-etä...` (tai *rclone-etäkohde* `Alt+F1`/`Alt+F2`-luettelon osassa *Yhteys*) avaa yhteyshallinnan kuten muillakin protokollilla (ohjeen sivu *Yhteydet*). Tallennettujen yhteyksiesi alla se luettelee kaikki etäkohteet, jotka `rclone config` on määrittänyt, ja niiden tyypin; valitse yksi ja paina *Yhdistä*. `Ctrl+R` lukee luettelon uudelleen.

- *Etäkohde* on etäkohteen nimi täsmälleen sellaisena kuin `rclone config` sen nimesi.
- *Hakemisto* on paikka, josta paneeli alkaa; tyhjä on etäkohteen juuri.
- *Määritä...* ajaa komennon `rclone config` ikkunassa etäkohteiden määrittämistä, muuttamista tai poistamista varten.

Salattuna säilytetty rclone-määritys kysyy salasanansa kerran, ja sen voi säilyttää työpöydän avainnipussa.

Komentoriviltä: `nav rclone://REMOTE/dir`.

## Mikä toimii

Luettelointi, katselu, muokkaus, kopiointi sinne ja sieltä, hakemistojen luominen, uudelleennimeäminen ja poistaminen toimivat kuten levyllä, siinä määrin kuin palvelu sallii: etäkohteessa, joka ei osaa nimetä hakemistoa uudelleen, hakemisto kopioidaan ja alkuperäinen poistetaan.
