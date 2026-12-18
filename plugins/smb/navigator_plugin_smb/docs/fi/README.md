# SMB (Windows-jako)

SMB-laajennus avaa paneeliin Windows- tai Samba-jaon tiedostot: voit selata niitä, katsella ja muokata tiedostoja sekä kopioida niitä sinne ja sieltä `F5`:llä. Se tarvitsee Python-paketin `smbprotocol`, joka asentuu laajennuksen mukana.

## Jaon avaaminen

`Työkalut > Yhteys > SMB (Windows-jako)...` (tai *SMB* `Alt+F1`/`Alt+F2`-luettelon osassa *Yhteys*) avaa yhteyshallinnan kuten muillakin protokollilla (ohjeen sivu *Yhteydet*). Rivin *Jako/hak.* ensimmäinen nimi on jako, ja sitä seuraava osa on hakemisto sen sisällä: `public/docs`. Tyhjäksi jätettynä paneeli luettelee palvelimen jaot.

Salasana kysytään, kun palvelin sitä vaatii, ja sen voi säilyttää työpöydän avainnipussa. Ilman *Käyttäjä*-kenttää Navigator yhdistää vieraana tai Kerberos-lipulla, joka sinulla jo on.

Komentoriviltä: `nav smb://user@server/share/dir`.

## Mikä toimii

Luettelointi, katselu, muokkaus, kopiointi sinne ja sieltä, hakemistojen luominen, uudelleennimeäminen ja poistaminen toimivat kuten levyllä. Windowsin oikeuksia ei näytetä eikä muuteta.
