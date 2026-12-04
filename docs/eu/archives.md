# Artxiboak

Navigatorrek artxibo bat karpeta gisa erakusten du: zip edo tar fitxategi batean `Enter` sakatzean barrura sartzen
da, eta barruko fitxategiak beste edozein bezala ikusi eta kopiatu daitezke kanpora. Orri honetan artxiboak irekitzea,
sortzea eta deskonprimitzea azaltzen da.

## Ireki artxibo bat

![Zip fitxategi bat panel batean irekita ikuspegi xehatuan: bere karpetak eta fitxategiak tamainarekin, tamaina paketatuarekin, ratioarekin eta datarekin, eta kurtsorearen azpiko fitxategiaren tamaina paketatua eta ratioa](shots/open-archive.svg)

Artxibo baten gainean `Enter` edo `Ctrl+PgDn` sakatzean barrura sartzen da; goiko aldeko `..` aukerak kanpora
ateratzen du. `Enter`-ek artxibo bat izenaren bidez ezagutzen du: `.zip`, `.tar.gz`, `.7z`, `.deb` eta
horrelakoak. *Fitxategia > Artxiboa > Ireki artxiboa* aukerak, edo `Ctrl+PgDn`-ek, kurtsorearen azpiko fitxategia
artxibo gisa irekitzen du izena edozein dela ere; hala begiratu daiteke liburutegi estatiko baten (`.a`) barrura,
edo `Enter`-ek exekutatuko lukeen AppImage baten barrura. Ezarpenen [Fitxategi-panelak](settings.md#fitxategi-panelak)
orrian *ENTER: artxiboak ireki* desmarkatuta badago, `Ctrl+PgDn`-ek bakarrik egiten du.

Barruan, `F5`-ek fitxategiak kanpora kopiatzen ditu. Formatua alda daitekeen tokian, `F8`-k fitxategiak ezabatzen
ditu eta fitxategiak barrura ere kopia daitezke. Ikuspegi xehatuak fitxategi bakoitzaren tamaina paketatua eta
zenbat paketatu den erakusten ditu.

| Formatua | Zer behar duen | Alda daiteke |
|---|---|---|
| ZIP, TAR, eta gzip, bzip2 edo xz bidez paketatutako TAR | Ezer ez | Bai |
| gzip, bzip2, xz edo lzma bidez paketatutako fitxategi bakarra | Ezer ez | Fitxategi hori bakarrik |
| zstd bidez paketatutako TAR edo fitxategi bakarra | `zstd` programa, Python 3.14 baino lehen | Bai; fitxategi bakarra, fitxategi hori bakarrik |
| 7Z | 7-Zip (`7z`, `7zz` edo `7za`) | Bai |
| RAR | `unrar`, edo 7-Zip-en `7z` edo `7zz` | RARLAB-en `rar` programarekin bakarrik |
| Debian eta RPM paketeak, CPIO, liburutegi estatikoak (`.a`) | Ezer ez | Ez |
| SquashFS irudiak eta AppImage-ak | `unsquashfs`, squashfs-tools paketekoa | Ez |

Programa bat falta denean, `Enter`-ek fitxategia exekutatu beharrean zein instalatu behar den esaten du.
Pasahitza duen artxibo batek pasahitza eskatzen du.

## Probatu artxibo bat

Artxibo baten barruan, *Fitxategia > Artxiboa > Probatu artxiboa* aukerak hautatutako fitxategiak osorik irakurtzen
ditu eta bakoitza egiaztatzen du, edo artxibo osoa kurtsorea `..` gainean dagoenean eta ezer markatuta ez dagoenean.
Egiaztapenean huts egiten duen fitxategia izenez aipatzen da. [Erauzi](#erauzi-fitxategiak) koadroko *Probatu
soilik* aukerak berdin egiten du kanpotik.

## Sortu artxibo bat

`Shift+F1` edo *Fitxategia > Artxiboa > Sortu artxiboa* aukerak hautapena artxibo berri batean paketatzen du.

![Sortu artxiboa koadroa: artxiboaren izena, mota, konpresioa eta hiru aukera](shots/create-archive.svg)

- *Artxibatu hona* artxiboaren izena da. Lerroa beste panelaren karpetan irekitzen da; karpetarik gabeko izen
  batek artxiboa uneko karpetan sortzen du. *Zuhaitza* aukerak karpeta zuhaitz batetik hautatzen du. Artxiboa
  lehendik badago, gehitu nahi duzun ala ordezkatu nahi duzun galdetzen da.
- *Artxibo-mota* aukerak formatua aukeratzen du. Izenaren amaiera motari dagokiona izaten da, eta amaiera bat
  idazteak mota aukeratzen du. Instalatu gabeko programa bat behar duen mota grisez agertzen da, eta botoien
  gaineko lerroak zein den esaten du.
- *Konpresioa* aukerak denbora tamainaren truke ematen du, *Bat ere ez* mailatik *Ultra* mailara. Formatuak ez
  dituen mailak grisez agertzen dira; TAR hutsak ez du bat ere.
- *Pasahitza* aukerak artxiboa zifratzen du. ZIP eta 7Z formatuetarako dago, 7-Zip instalatuta dagoenean, eta RAR
  formaturako. Bigarren aldiz idazteko eskatzen da.

Aukerak:

- *Gorde bide-izenak* aukerak fitxategi bakoitzaren karpetak artxiboaren barruan gordetzen ditu, ez izena
  bakarrik.
- *Mugitu fitxategiak* aukerak fitxategiak ezabatzen ditu artxiboan sartu ondoren.
- *Jarraitu estekei* aukerak esteka batek seinalatzen duena paketatzen du, ez esteka bera.

## Erauzi fitxategiak

![Erauzi fitxategiak koadroa: non erauzi, Erauzi bide-izenekin markatuta, Probatu soilik, eta OK, Utzi, Zuhaitza eta Laguntza botoiak](shots/extract.svg)

Artxibo baten gainean `Shift+F2` edo *Fitxategia > Artxiboa > Erauzi artxiboa* aukerak izendatzen duzun karpetan
deskonprimitzen du. Artxibo baten barruan, *Erauzi hona* aukerak hautapena deskonprimitzen du.

- *Erauzi bide-izenekin* aukerak artxiboaren karpetak sortzen ditu. Hori gabe, fitxategi guztiak zuzenean helburuko
  karpetara doaz.
- *Probatu soilik* aukerak artxiboan akatsik dagoen egiaztatzen du eta ez du ezer idazten.

*Zuhaitza* aukerak helburuko karpeta zuhaitz batetik hautatzen du.
