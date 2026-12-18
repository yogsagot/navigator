# FTP

Plugin FTP avab paneelil FTP- või FTPS-serveri failid: saate neid sirvida, faile vaadata ja redigeerida ning kopeerida neid sinna ja sealt klahviga `F5`. See ei vaja midagi paigaldatut: FTP on Pythoni osa.

## Serveri avamine

`Tööriistad > Ühendus > FTP...` (või *FTP* `Alt+F1`/`Alt+F2` loendi osas *Ühendus*) avab ühenduste halduri nagu teistel protokollidel (abi leht *Ühendused*), ühe lisareaga:

- *Krüpteeri TLS-iga (FTPS)*: kui see on märgitud, liiguvad seanss ja andmed üle TLS-i (`ftps://`); märkimata on tavaline FTP
  (`ftp://`). Uus ühendus algab märkimata.

Kui *Kasutaja* jääb tühjaks, logitakse sisse anonüümsena. Parooli küsitakse, kui server seda soovib, ja seda saab hoida töölaua võtmerõngas.

Käsurealt: `nav ftp://user@host/dir` või `nav ftps://host/`.

## Mis töötab

Loetlemine, vaatamine, redigeerimine, sisse ja välja kopeerimine, kataloogide loomine, ümbernimetamine, kustutamine ja õiguste muutmine töötavad nagu kettal. Server, mis loetleb oma failid käsuga `MLSD`, annab nende täpsed ajad; vanema serveri `LIST` loetakse nii hästi, kui saab. Ühendus, mille server katkestab, luuakse uuesti.
