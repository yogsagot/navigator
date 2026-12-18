# SMB (Windows-deild)

SMB-viðbótin opnar skrár Windows- eða Samba-deildar í spjaldi: flettu í þeim, skoðaðu og breyttu skrám, og afritaðu þær inn og út með `F5`. Hún þarf Python-pakkann `smbprotocol`, sem fylgir með þegar viðbótin er sett upp.

## Deild opnuð

`Tól > Tenging > SMB (Windows-deild)...` (eða *SMB* undir *Tenging* í lista `Alt+F1`/`Alt+F2`) opnar tengingastjóra eins og hjá hinum samskiptareglunum (síðan *Tengingar* í hjálpinni). Fyrsta nafnið í línunni *Deild/mappa* er deildin, og það sem kemur á eftir er mappa inni í henni: `public/docs`. Sé línan skilin eftir auð listar spjaldið deildir netþjónsins.

Beðið er um lykilorð þegar netþjónninn vill fá það, og hægt er að geyma það í lyklakippu skjáborðsins. Sé *Notandi* auður tengist Navigator sem gestur, eða með Kerberos-miða sem þú hefur þegar.

Frá skipanalínunni: `nav smb://user@server/share/dir`.

## Hvað virkar

Listun, skoðun, breytingar, afritun inn og út, gerð mappa, endurnefning og eyðing virka eins og á diskinum. Windows-heimildir eru hvorki sýndar né þeim breytt.
