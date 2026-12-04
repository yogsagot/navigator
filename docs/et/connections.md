# Ühendused

Kuidas paneel serverisse paigutatakse ja kuidas kasutatavaid ühendusi hoitakse. Mis iga koht on ja teised viisid
sinna jõudmiseks on lehel [Kohad peale ketta](drives.md).

## Ühenduste haldur

Iga menüü *Tööriistad > Ühendus* käsk, näiteks *SSH (SFTP)* (`Alt+F11`), avab vasakul selle protokolli jaoks
hoitavad ühendused ja paremal ühe ühenduse read.

![SSH ühenduse aken: kolm salvestatud ühendust vasakul, esimese nimi, host, kasutaja, port ja kataloog paremal](shots/link-manager.svg)

- Aken avaneb tühjade ridadega. Täitke need ja vajutage hoidmata ühenduse jaoks *Ühenda*.
- Valige ühendus jaotises *Salvestatud*, et panna see ridadesse. Topeltklõps ühendab sellega.
- *Uus* teeb hoitava ühenduse nimega, mille saate üle kirjutada. *Salvesta* hoiab muudetu; muudetud ühendus on
  märgitud `*` ja sellest lahkudes küsitakse, kas salvestada. *Kustuta* eemaldab ühenduse.
- *Ühenda* saadab aktiivse paneeli sinna. Menüüst *Tööriistad > Kaugkest* avab see hoopis kesta aknas.

Read on [ühenduse](#ühendus) read. Iga neist jätab meelde, mis seal enne oli; `Down` real avab selle ajaloo.

SSH halduril on veel kolm:

- *ssh valikud* antakse `ssh`-ile, kui avatakse kaugkest.
- *Edastused* määrab ühenduse [pordiedastused](#pordiedastused).
- *Kopeeri võti* paneb ühe teie avalikest võtmetest serverisse, nii et hilisemad ühendused ei vaja parooli.

rclone halduri *Seadista* käivitab `rclone config`, et kaugkohti seadistada.

## Ühendus

![Täidetud SSH ühenduse aken: host, kasutaja, port, kataloog ja nimi ning Salvesta ühenduste loendisse](shots/connect.svg)

| Rida | Mis see on |
|---|---|
| *Host* | Serveri nimi või aadress. SSH puhul töötab `Host` nimi failist `~/.ssh/config` ja see, mida fail ütleb, täidab tühja jäetud kasutaja ja pordi |
| *Kasutaja* | Kasutaja, kelle nimel ühendutakse |
| *Port* | Port, kui see pole protokolli tavaline |
| *Kataloog* | Kus paneel serveris algab |
| *Nimi* | Nimi, mille all ühendust hoitakse |

Read erinevad protokollide vahel veidi: FTP-ühendusel on *Krüpteeri TLS-iga*, mis teeb sellest FTPS-i, ja GVfs/KIO
kohal on ainult *Nimi* ja *URI*.

*Salvesta ühenduste loendisse* salvestab ühenduse selle nime all, et sellega uuesti ühe sammuga ühenduda.

## Paroolid ja salafraasid

Serveri parooli või privaatvõtme salafraasi küsitakse, kui ühendus seda vajab. *Salvesta võtmerõngasse* jätab selle
meelde töölaua võtmerõngas, et seda enam ei küsitaks. See on näha ainult seal, kus on võtmerõngas, kus seda hoida.

## Tundmatu hostivõti

Esimesel korral SSH serveriga ühendudes pole selle hostivõtit failis `~/.ssh/known_hosts` ja teilt küsitakse, kas
jätkata, nagu küsib `ssh`.

![Küsimus Tundmatu SSH-host: host, selle võtme tüüp ja sõrmejälg ning nupud Nõustu, Salvesta ja Loobu](shots/host-key.svg)

- *Nõustu* usaldab võtit ainult selle ühenduse jaoks.
- *Salvesta* kirjutab selle ka faili `~/.ssh/known_hosts`, et teilt enam ei küsitaks.
- *Loobu* ei ühendu.

Enne nõustumist võrrelge näidatud sõrmejälge sellega, mille te serveri administraatorilt saite.

## Pordiedastused

*Edastused* SSH halduris loetleb ühenduse pordiedastused. *Lisa*, *Muuda* ja *Kustuta* muudavad loendit, mida hoitakse
koos ühendusega, kui salvestate.

![Pordiedastuste aken: kaks kohalikku edastust, üks kaug- ja üks dünaamiline SOCKS-edastus, nuppudega Lisa, Muuda ja Kustuta](shots/port-forwards.svg)

| Liik | Mida see teeb |
|---|---|
| *Kohalik (-L)* | Port sellel masinal viib sihtkohta, mida kaudu server jõuab |
| *Kaug (-R)* | Port serveris viib sihtkohta, mida sellelt masinalt jõuab |
| *Dünaamiline, SOCKS (-D)* | Port sellel masinal on SOCKS-puhverserver läbi serveri |

*Kuulamisaadress* ja *Kuulamisport* on ots, mis ühendusi ootab, ning *Sihthost* ja *Sihtport* see, kuhu need
saadetakse. Dünaamilisel edastusel sihtkohta pole.

## Salvestatud ühendused

*Tööriistad > Salvestatud ühendused* loetleb kõigi protokollide hoitavad ühendused ühes aknas. *Ühenda* avab kursori
all oleva, *Muuda* muudab seda, *Lisa* teeb uue ja *Kustuta* eemaldab selle. Muudatused jäävad alles, kui lahkute
nupuga *OK*.

![Salvestatud ühenduste aken: viis ühendust SFTP, FTP, SMB ja S3 kaudu, igaühel nimi, protokoll ja server](shots/saved-links.svg)

*Tööriistad > Katkesta ühendus*, `Alt+H`, sulgeb ühenduse; paneel, mis seda näitas, läheb tagasi kettale.
