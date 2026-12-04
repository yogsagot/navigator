# Konexioak

Panel bat zerbitzari batean nola jartzen den, eta erabiltzen dituzun konexioak nola gordetzen diren. Leku mota
bakoitza zer den, eta horietara iristeko beste moduak, [Diskoaz besteko lekuak](drives.md) orrian daude.

## Esteka-kudeatzailea

*Tresnak > Esteka* menuko sarrera bakoitzak, hala nola *SSH (SFTP)* (`Alt+F11`), protokolo horretarako gordetako
konexioak irekitzen ditu ezkerrean, eta konexio baten lerroak eskuinean.

![SSH esteka koadroa: gordetako hiru konexio ezkerrean, lehenaren izena, ostalaria, erabiltzailea, ataka eta karpeta eskuinean](shots/link-manager.svg)

- Koadroa lerroak hutsik dituela irekitzen da. Bete itzazu eta sakatu *Konektatu* gordetzen ez den konexio baterako.
- Aukeratu konexio bat *Gordetakoak* azpian lerroetan jartzeko. Klik bikoitzak hari konektatzen du.
- *Berria* aukerak gordetako konexio bat sortzen du, gainetik idatz dezakezun izen batekin. *Gorde* aukerak
  aldatu duzuna gordetzen du; aldatutako konexioa `*` batekin markatzen da, eta uzteak gorde nahi duzun galdetzen
  du. *Ezabatu* aukerak konexioa kentzen du.
- *Konektatu* aukerak panel aktiboa hara bidaltzen du. *Tresnak > Urruneko shell-a* menutik, aldiz, shell bat
  irekitzen du leiho batean.

Lerroak [konexio baten](#konexio-bat) lerroak dira. Bakoitzak lehen zuena gogoratzen du; lerro batean `Down`
sakatzean bere historia irekitzen da.

SSH kudeatzaileak beste hiru ditu:

- *ssh aukerak* `ssh`-ri pasatzen zaizkio urruneko shell bat irekitzen denean.
- *Birbideratzeak* aukerak konexioaren [ataka-birbideratzeak](#ataka-birbideratzeak) ezartzen ditu.
- *Kopiatu gakoa* aukerak zure gako publikoetako bat zerbitzarian jartzen du, geroko konexioek pasahitzik behar ez
  dezaten.

rclone kudeatzailearen *Konfiguratu* aukerak `rclone config` exekutatzen du urruneko diskoak ezartzeko.

## Konexio bat

![Beteta dagoen SSH esteka koadroa: ostalaria, erabiltzailea, ataka, karpeta eta izena, eta Gorde esteken zerrendan](shots/connect.svg)

| Lerroa | Zer den |
|---|---|
| *Ostalaria* | Zerbitzariaren izena edo helbidea. SSH-rako, `~/.ssh/config` fitxategiko `Host` izen batek balio du, eta fitxategiak dioenak hutsik utzitako erabiltzailea eta ataka betetzen ditu |
| *Erabiltz* | Konektatzeko erabiltzailea |
| *Ataka* | Ataka, protokoloaren ohikoa ez denean |
| *Karpeta* | Panela zerbitzarian non hasten den |
| *Izena* | Konexioa gordetzen den izena |

Lerroak pixka bat aldatzen dira protokoloaren arabera: FTP konexio batek *Zifratu TLS bidez* du, FTPS egiten duena,
eta GVfs/KIO leku batek *Izena* eta *URI* bakarrik ditu.

*Gorde esteken zerrendan* aukerak konexioa bere izenaz gordetzen du, urrats batean berriro konektatzeko.

## Pasahitzak eta pasaesaldiak

Zerbitzari baten pasahitza, edo gako pribatu baten pasaesaldia, konexioak behar duenean eskatzen da. *Gorde
gako-sortan* aukerak mahaigainaren gako-sortan gogoratzen du, eta ez da berriro eskatzen. Gordetzeko gako-sorta
dagoen tokian bakarrik agertzen da.

## Ostalariaren gako ezezaguna

SSH zerbitzari batera lehen aldiz konektatzean, bere ostalari-gakoa ez dago `~/.ssh/known_hosts` fitxategian, eta
jarraitu nahi duzun galdetzen da, `ssh`-k bezala.

![SSH ostalari ezezaguna galdera: ostalaria, bere gako-mota eta hatz-marka, eta Onartu, Gorde eta Utzi botoiak](shots/host-key.svg)

- *Onartu* aukerak gakoa konexio honetarako bakarrik fidatzen du.
- *Gorde* aukerak `~/.ssh/known_hosts` fitxategian ere idazten du, berriro galdetu ez dezaten.
- *Utzi* aukerak ez du konektatzen.

Onartu aurretik, alderatu erakusten den hatz-marka zerbitzariaren administratzaileak eman dizunarekin.

## Ataka-birbideratzeak

SSH kudeatzaileko *Birbideratzeak* aukerak konexio baten ataka-birbideratzeak zerrendatzen ditu. *Gehitu*,
*Editatu* eta *Ezabatu* aukerek zerrenda aldatzen dute, eta hori konexioarekin batera gordetzen da gordetzen
duzunean.

![Ataka-birbideratzeak koadroa: bi birbideratze lokal, urruneko bat eta SOCKS dinamiko bat, Gehitu, Editatu eta Ezabatu botoiekin](shots/port-forwards.svg)

| Mota | Zer egiten duen |
|---|---|
| *Lokala (-L)* | Makina honetako ataka batek helburura darama, zerbitzaritik iritsita |
| *Urrunekoa (-R)* | Zerbitzariko ataka batek helburura darama, makina honetatik iritsita |
| *Dinamikoa, SOCKS (-D)* | Makina honetako ataka bat zerbitzariaren bidezko SOCKS proxy bat da |

*Entzute-helbidea* eta *Entzute-ataka* konexioen zain dagoen muga dira, eta *Helburuko ostalaria* eta *Helburuko
ataka* hara bidaltzen diren tokia. Birbideratze dinamikoak ez du helbururik.

## Gordetako estekak

*Tresnak > Gordetako estekak* aukerak protokolo guztien gordetako konexioak koadro bakar batean zerrendatzen ditu.
*Konektatu* aukerak kurtsorearen azpikoa irekitzen du, *Editatu* aukerak aldatzen du, *Gehitu* aukerak berri bat
sortzen du eta *Ezabatu* aukerak kentzen du. Aldaketak *OK* sakatuta irtetean gordetzen dira.

![Gordetako estekak koadroa: SFTP, FTP, SMB eta S3 bidezko bost konexio, bakoitza bere izenarekin, protokoloarekin eta zerbitzariarekin](shots/saved-links.svg)

*Tresnak > Deskonektatu*, `Alt+H`, aukerak konexio bat ixten du; hura erakusten ari zen panela diskora itzultzen
da.
