# rclone

rclone-viðbótin opnar í spjaldi hvaða fjarstað sem `rclone` þekkir: Google Drive, OneDrive, Dropbox, Box, pCloud, Mega, Backblaze B2, WebDAV-netþjón og um sjötíu í viðbót. Flettu í þeim, skoðaðu og breyttu skrám, og afritaðu þær inn og út með `F5`. Hún þarf skipunina `rclone`; án hennar er færsla hennar grá.

## Fjarstaður opnaður

`Tól > Tenging > rclone-fjarstaður...` (eða *rclone-fjarstaður* undir *Tenging* í lista `Alt+F1`/`Alt+F2`) opnar tengingastjóra eins og hjá hinum samskiptareglunum (síðan *Tengingar* í hjálpinni). Fyrir neðan vistaðar tengingar þínar listar hann alla fjarstaði sem `rclone config` hefur sett upp, með tegund þeirra; veldu einn og ýttu á *Tengjast*. `Ctrl+R` les listann aftur.

- *Fjarstaður* er heiti fjarstaðarins, nákvæmlega eins og `rclone config` nefndi hann.
- *Mappa* er þar sem spjaldið byrjar; autt er rót fjarstaðarins.
- *Stilla...* keyrir `rclone config` í glugga, til að setja upp fjarstaði, breyta þeim eða fjarlægja þá.

rclone-stillingar sem geymdar eru dulkóðaðar biðja einu sinni um lykilorðið sitt, og hægt er að geyma það í lyklakippu skjáborðsins.

Frá skipanalínunni: `nav rclone://REMOTE/dir`.

## Hvað virkar

Listun, skoðun, breytingar, afritun inn og út, gerð mappa, endurnefning og eyðing virka eins og á diskinum, eins langt og þjónustan leyfir: á fjarstað sem getur ekki endurnefnt möppu er mappan afrituð og upprunalega mappan eydd.
