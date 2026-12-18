# FTP

FTP-viðbótin opnar skrár FTP- eða FTPS-netþjóns í spjaldi: flettu í þeim, skoðaðu og breyttu skrám, og afritaðu þær inn og út með `F5`. Hún þarf ekkert uppsett: FTP er hluti af Python.

## Netþjónn opnaður

`Tól > Tenging > FTP...` (eða *FTP* undir *Tenging* í lista `Alt+F1`/`Alt+F2`) opnar tengingastjóra eins og hjá hinum samskiptareglunum (síðan *Tengingar* í hjálpinni), með einni línu í viðbót:

- *Dulkóða með TLS (FTPS)*: sé hakað við fara setan og gögnin um TLS (`ftps://`); sé ekki hakað við, venjulegt FTP
  (`ftp://`). Ný tenging byrjar án haks.

Sé *Notandi* skilinn eftir auður er skráð inn sem nafnlaus (anonymous). Beðið er um lykilorð þegar netþjónninn vill fá það, og hægt er að geyma það í lyklakippu skjáborðsins.

Frá skipanalínunni: `nav ftp://user@host/dir`, eða `nav ftps://host/`.

## Hvað virkar

Listun, skoðun, breytingar, afritun inn og út, gerð mappa, endurnefning, eyðing og breyting heimilda virka eins og á diskinum. Netþjónn sem listar skrárnar sínar með `MLSD` gefur nákvæma tíma þeirra; `LIST` eldri netþjóns er lesið eins vel og hægt er. Tenging sem netþjónninn slítur er gerð aftur.
