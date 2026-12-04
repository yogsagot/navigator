# Tengingar

Hvernig spjald er sett á netþjón, og hvernig tengingarnar sem þú notar eru geymdar. Hvað hver tegund staðar er, og
hinar leiðirnar til að ná í einn, er í [Aðrir staðir en diskurinn](drives.md).

## Tengingastjórinn

Hvert atriði *Tól > Tenging*, svo sem *SSH (SFTP)* (`Alt+F11`), opnar geymdu tengingarnar fyrir þá samskiptareglu
vinstra megin og línur einnar tengingar hægra megin.

![SSH-tengingarglugginn: þrjár vistaðar tengingar til vinstri, nafn, vél, notandi, gátt og mappa þeirrar fyrstu til hægri](shots/link-manager.svg)

- Glugginn opnast með línurnar tómar. Fylltu þær út og ýttu á *Tengjast* fyrir tengingu sem er ekki geymd.
- Veldu tengingu undir *Vistaðar* til að setja hana í línurnar. Tvísmellur tengist henni.
- *Ný* býr til geymda tengingu, undir nafni sem þú getur skrifað yfir. *Vista* geymir það sem þú breyttir; breytt
  tenging er merkt `*`, og þegar henni er yfirgefið er spurt hvort vista eigi. *Eyða* fjarlægir tenginguna.
- *Tengjast* sendir virka spjaldið þangað. Úr *Tól > Fjarskel* opnar hún skel í glugga í staðinn.

Línurnar eru línur [tengingar](#tenging). Hver man hvað hún innihélt áður; `Down` á línu opnar feril hennar.

SSH-stjórinn hefur þrjú í viðbót:

- *SSH-valkostir* eru sendir til `ssh` þegar fjarskel er opnuð.
- *Framsendingar* stilla [gáttarframsendingar](#gáttarframsendingar) tengingarinnar.
- *Afrita lykil* setur einn af opinberu lyklunum þínum á netþjóninn, svo síðari tengingar þurfi ekkert lykilorð.

*Stilla* í rclone-stjóranum keyrir `rclone config` til að setja upp fjarstaði.

## Tenging

![SSH-tengingarglugginn útfylltur: vél, notandi, gátt, mappa og nafn, og Geyma í tengingalista](shots/connect.svg)

| Lína | Hvað hún er |
|---|---|
| *Vél* | Nafn eða vistfang netþjónsins. Fyrir SSH virkar `Host`-nafn úr `~/.ssh/config`, og það sem skráin segir fyllir út notanda og gátt sem eru skilin eftir tóm |
| *Notandi* | Notandinn sem tengst er sem |
| *Gátt* | Gáttin, þegar hún er ekki sú venjulega fyrir samskiptaregluna |
| *Mappa* | Þar sem spjaldið byrjar á netþjóninum |
| *Nafn* | Nafnið sem tengingin er geymd undir |

Línurnar eru örlítið ólíkar milli samskiptareglna: FTP-tenging hefur *Dulkóða með TLS*, sem gerir hana að FTPS,
og GVfs/KIO-staður hefur aðeins *Nafn* og *URI*.

*Geyma í tengingalista* vistar tenginguna undir nafni hennar, til að tengjast aftur í einu skrefi.

## Lykilorð og lykilfrasar

Lykilorð netþjóns, eða lykilfrasi einkalykils, er beðið um þegar tengingin þarfnast þess. *Vista í lyklakippu*
man það í lyklakippu skjáborðsins, svo ekki er beðið um það aftur. Það er aðeins sýnt þar sem lyklakippa er til
að geyma það í.

## Óþekktur gestgjafalykill

Í fyrsta sinn sem þú tengist SSH-netþjóni er gestgjafalykill hans ekki í `~/.ssh/known_hosts`, og þú ert spurð(ur)
hvort halda eigi áfram, eins og `ssh` spyr.

![Spurningin um óþekktan SSH-gestgjafa: vélin, lyklagerð hennar og fingrafar, og hnapparnir Samþykkja, Vista og Hætta við](shots/host-key.svg)

- *Samþykkja* treystir lyklinum aðeins fyrir þessa tengingu.
- *Vista* skrifar hann líka í `~/.ssh/known_hosts`, svo þú sért ekki spurð(ur) aftur.
- *Hætta við* tengist ekki.

Berðu fingrafarið sem er sýnt saman við það sem þú fékkst frá kerfisstjóra netþjónsins áður en þú samþykkir.

## Gáttarframsendingar

*Framsendingar* í SSH-stjóranum telja upp gáttarframsendingar tengingar. *Bæta við*, *Breyta* og *Eyða* breyta
listanum, sem er geymdur með tengingunni þegar þú vistar.

![Gluggi gáttarframsendinga: tvær staðbundnar framsendingar, ein fjartengd og ein kvik SOCKS, með Bæta við, Breyta og Eyða](shots/port-forwards.svg)

| Tegund | Hvað hún gerir |
|---|---|
| *Staðbundin (-L)* | Gátt á þessari vél leiðir á áfangastaðinn, náð í frá netþjóninum |
| *Fjartengd (-R)* | Gátt á netþjóninum leiðir á áfangastaðinn, náð í frá þessari vél |
| *Kvik, SOCKS (-D)* | Gátt á þessari vél er SOCKS-milliþjónn í gegnum netþjóninn |

*Hlustunarvistfang* og *Hlustunargátt* eru endinn sem bíður eftir tengingum, og *Markvél* og *Markgátt* þangað
sem þær eru sendar. Kvik framsending hefur engan áfangastað.

## Vistaðar tengingar

*Tól > Vistaðar tengingar* telur upp geymdar tengingar allra samskiptareglna í einum glugga. *Tengjast* opnar
þá sem er undir bendlinum, *Breyta* breytir henni, *Bæta við* býr til nýja og *Eyða* fjarlægir hana. Breytingarnar
eru geymdar þegar þú ferð út með *Í lagi*.

![Vistaðar tengingar-glugginn: fimm tengingar yfir SFTP, FTP, SMB og S3, hver með nafn sitt, samskiptareglu og netþjón](shots/saved-links.svg)

*Tól > Aftengja*, `Alt+H`, lokar tengingu; spjald sem sýndi hana fer aftur á diskinn.
