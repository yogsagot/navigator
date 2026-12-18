# rclone

Plugin rclone avab paneelil mis tahes kaugkoha, mida `rclone` tunneb – Google Drive, OneDrive, Dropbox, Box, pCloud, Mega, Backblaze B2, WebDAV-server ja umbes seitsekümmend muud: saate neid sirvida, faile vaadata ja redigeerida ning kopeerida neid sinna ja sealt klahviga `F5`. See vajab käsku `rclone`; ilma selleta on selle kirje hall.

## Kaugkoha avamine

`Tööriistad > Ühendus > rclone kaugkoht...` (või *rclone kaugkoht* `Alt+F1`/`Alt+F2` loendi osas *Ühendus*) avab ühenduste halduri nagu teistel protokollidel (abi leht *Ühendused*). Teie salvestatud ühenduste all loetleb see kõik kaugkohad, mille käsk `rclone config` on seadistanud, koos nende liigiga; valige üks ja vajutage *Ühenda*. `Ctrl+R` loeb loendi uuesti.

- *Kaugkoht* on kaugkoha nimi täpselt nii, nagu käsk `rclone config` selle nimetas.
- *Kataloog* on koht, kust paneel alustab; tühi tähendab kaugkoha juurt.
- *Seadista...* käivitab aknas käsu `rclone config`, et kaugkohti seadistada, muuta või eemaldada.

Krüpteeritult hoitud rclone'i seadistus küsib oma parooli üks kord ja seda saab hoida töölaua võtmerõngas.

Käsurealt: `nav rclone://REMOTE/dir`.

## Mis töötab

Loetlemine, vaatamine, redigeerimine, sisse ja välja kopeerimine, kataloogide loomine, ümbernimetamine ja kustutamine töötavad nagu kettal, niivõrd kui teenus seda lubab: kaugkohas, mis ei saa kataloogi ümber nimetada, kopeeritakse kataloog ja originaal kustutatakse.
