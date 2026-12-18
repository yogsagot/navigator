# SMB (Windowsi jagatud kaust)

Plugin SMB avab paneelil Windowsi või Samba jagatud kausta failid: saate neid sirvida, faile vaadata ja redigeerida ning kopeerida neid sinna ja sealt klahviga `F5`. See vajab Pythoni paketti `smbprotocol`, mis paigaldatakse koos pluginaga.

## Jagatud kausta avamine

`Tööriistad > Ühendus > SMB (Windowsi jagatud kaust)...` (või *SMB* `Alt+F1`/`Alt+F2` loendi osas *Ühendus*) avab ühenduste halduri nagu teistel protokollidel (abi leht *Ühendused*). Rea *Jagatud kaust/kat.* esimene nimi on jagatud kaust ja sellele järgnev on kataloog selle sees: `public/docs`. Kui rida jääb tühjaks, loetleb paneel serveri jagatud kaustad.

Parooli küsitakse, kui server seda soovib, ja seda saab hoida töölaua võtmerõngas. Kui *Kasutaja* puudub, ühendub Navigator külalisena või teil juba oleva Kerberose piletiga.

Käsurealt: `nav smb://user@server/share/dir`.

## Mis töötab

Loetlemine, vaatamine, redigeerimine, sisse ja välja kopeerimine, kataloogide loomine, ümbernimetamine ja kustutamine töötavad nagu kettal. Windowsi õigusi ei näidata ega muudeta.
