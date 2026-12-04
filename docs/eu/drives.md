# Diskoa ez diren lekuak

Panel batek zure diskoko karpetak baino gehiago erakuts ditzake. Edonon dagoela ere, fitxategiak modu berean ikusten,
editatzen, kopiatzen eta ezabatzen dira.

## Artxiboak

Artxibo baten gainean `Enter` sakatuz, zip edo tar fitxategi batean adibidez, barrura sartzen da karpeta balitz
bezala. Kopiatu fitxategiak handik kanpora, edo barrura, `F5` teklarekin. [Artxiboak](archives.md) orriak sortzea eta
erauztea azaltzen du.

## Zerbitzariak, edukiontziak eta gailuak

*Tresnak > Esteka* aukerak beste makina edo zerbitzu bateko panel bat irekitzen du. Sarrera bakoitzak egin dituzun
konexioen zerrenda gordetzen du, berriro konektatzeko; [Konexioak](connections.md) orriak bere koadroa deskribatzen du.

| Sarrera | Zer atzitzen duen |
|---|---|
| *SSH (SFTP)*, `Alt+F11` | Zerbitzari bat SSH bidez |
| *FTP* | FTP edo FTPS zerbitzari bat |
| *SMB* | Windows partekatze bat |
| *S3* | S3-ko edo antzeko zerbitzuko bucket bat |
| *Docker edukiontzia*, *Podman edukiontzia* | Martxan dagoen edukiontzi baten barruko fitxategiak |
| *Android gailua* | Telefono edo tableta bat, `adb` bidez |
| *rclone urrunekoa* | `rclone`-n ezarritako edozein urruneko, adibidez Google Drive edo Dropbox |
| *GVfs/KIO esteka* | Mahaigainak atzi dezakeen edozer, adibidez telefono bat MTP bidez edo WebDAV zerbitzari bat |

Sarrera bat grisez agertzen da behar duen programa instalatuta ez dagoenean; bere aholkuak programaren izena
esaten du.

Helbide bat ere idatz dezakezu karpeta bat eskatzen den lekuan, adibidez `sftp://user@host/dir` edo
`smb://host/share`.

*Tresnak > Urruneko shell-a* aukerak shell bat irekitzen du zerbitzarian, edukiontzian edo gailuan. *Tresnak >
Deskonektatu* aukerak, `Alt+H`, konexio bat ixten du; hura erakusten ari zen panela diskora itzultzen da.

## Bolumenak

*Diskoa > Bolumenak* aukerak diskoak eta euskarri aldagarriak zerrendatzen ditu, eta muntatu, desmuntatu eta
ateratzen ditu.

![Bolumenak leihoa: hiru bolumen beren motarekin, zenbat bete dauden, eta leku librea eta tamaina](shots/volumes.svg)

### Disko-irudiak

Disko-irudi baten gainean, `.iso` edo `.img` fitxategi baten gainean, `Enter` sakatuz, edo kurtsorea horietako baten
gainean dagoela *Diskoa > Muntatu irudia* aukeratuz, irakurtzeko soilik muntatzen da eta panelean irekitzen da.
*Diskoa > Desmuntatu irudia* aukerak, irudiaren barruan edo gainean, berriro desmuntatzen du, eta barruan zeuden
panelak irudi-fitxategira itzultzen ditu. Honek udisks2 behar du, mahaigain gehienek exekutatzen dutena;
[Fitxategi-panelak](settings.md#fitxategi-panelak) ezarpen-orriko *ENTER: disko-irudiak muntatu* aukerak `Enter`
teklaren zatia desaktibatzen du.

## Zakarrontzia

![Zakarrontzia panel batean: karpeta bat eta ezabatutako lau fitxategi, eta kurtsorearen azpikoa nondik datorren eta noiz ezabatu zen](shots/trash.svg)

`F8` teklak diskoko fitxategiak Zakarrontzira mugitzen ditu ezabatu ordez, [Fitxategi-panelak](settings.md#fitxategi-panelak)
ezarpen-orrian *F8-k zakarrontzira* markatuta dagoenean. [Ezabatzea](file-operations.md#ezabatu) koadroak orduan
*Eraman zakarrontzira* markatuta du; desmarkatu fitxategiak betiko ezabatzeko. [Desegitea](file-operations.md#desegin),
`Ctrl+Z`, Zakarrontzirako azken mugimendua atzera ekartzen du.

*Diskoa > Zakarrontzia* aukerak, edo zakarrontzi-ikonoan klik bikoitzak, Zakarrontziko fitxategiak panel aktiboan
erakusten ditu. Panelaren azpiko lerroak kurtsorearen azpiko fitxategia nondik datorren eta noiz ezabatu zen esaten du.

- *Fitxategia > Leheneratu zakarrontzitik* aukerak hautatutako fitxategiak jatorrizko lekuan jartzen ditu berriro.
- Han `F8` teklak betiko ezabatzen ditu.
- `F5` teklak kopiatu egiten ditu, edozein karpetatik bezala.

*Diskoa > Hustu zakarrontzia* aukerak Zakarrontziko guztia betiko ezabatzen du, galdetu ondoren.

## Laster-markak

`Alt+F1` eta `Alt+F2` teklek ezkerreko eta eskuineko panelentzako laster-marka duten karpeten zerrenda irekitzen
dute, eta `Alt+C` teklak aktiborako. [Laster-markak](bookmarks.md) orriak zerrendaren teklak ditu.
