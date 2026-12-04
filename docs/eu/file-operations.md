# Fitxategi-eragiketak

Kopiatzeak, mugitzeak, estekatzeak, zatitzeak eta kodetzeak hautapenaren gainean lan egiten dute: panel aktiboko
fitxategi markatuak, edo kurtsorearen azpiko fitxategia ezer markatuta ez dagoenean. Gehienek beste panelaren
karpetan irekitzen dute, emaitza jartzeko leku gisa.

## Kopiatu eta mugitu

`F5`-ek hautapena kopiatzen du eta `F6`-k berrizendatu edo mugitzen du. Biek koadro bera irekitzen dute: nora joan
behar duen dioen lerro bat, kopia-moduak eta lau aukera.

![Kopiatu koadroa: nora kopiatu, lehendik dauden fitxategiekin zer egin, eta lau aukera](shots/copy.svg)

### Nora

Lerroan idazten duzunak erabakitzen du zer gertatzen den:

| Idazten duzuna | Zer esan nahi duen |
|---|---|
| Lehendik dagoen karpeta bat, edo `/` batean amaitzen den izen bat | Fitxategiak karpeta horretara doaz |
| `*` edo `?` duen izen bat | Fitxategi bakoitza maskara horrekin berrizendatzen da, joaten den tokian |
| Beste edozein izen, fitxategi bat hautatuta dagoenean | Fitxategiaren izen berria |
| Beste edozein izen, hainbat fitxategi hautatuta daudenean | Sortu eta barrura kopiatzeko karpeta bat |

Maskara bat izenari eta luzapenari bereiz aplikatzen zaie: `*.bak` aukerak fitxategi guztiei `bak` luzapena ematen
die. Punturik gabeko maskara batek izen osoa hartzen du, beraz `*` aukerak izen bakoitza bere horretan uzten du.

`F10`-ek, edo *Zuhaitza* botoiak, karpeta zuhaitz batetik hautatzen du. Lerroan `Down` sakatzean lehenago kopiatu
duzun lekuen historia irekitzen da.

### Lehendik dauden fitxategiekin zer egin

| Modua | Zer egiten duen |
|---|---|
| *Gainidatzi lehendik daudenak* | Galdetu gabe ordezkatzen ditu |
| *Erantsi lehendik daudenei* | Fitxategi bakoitza lehendik dagoenaren amaieran gehitzen du |
| *Galdetu gainidatzi aurretik* | Bakoitzarentzat galdetzen du. Erantzuna gainerako guztientzat balio dezala egin daiteke |
| *Saltatu lehendik daudenak* | Bere horretan uzten ditu eta besteak kopiatzen ditu |
| *Freskatu zaharrak* | Fitxategi bat ordezkatzen du soilik kopiatzen ari dena berriagoa denean |

Galdetzen duenean, *Berrizendatu* aukerak kopiari beste izen bat ematen uzten dizu.

### Aukerak

- *Egiaztatu leku librea* aukerak kopiatu aurretik gelditzen du helburuak leku gutxiegi duenean.
- *Gorde atributuak* aukerak baimenak, jabea eta orduak gordetzen ditu kopietan. Gorde ezin izan dena jakinarazten
  da; kopiak berak ongi amaitzen du.
- *Jarraitu estekei* aukerak esteka batek seinalatzen duena kopiatzen du, ez esteka bera.
- *Ezabatu jatorria* aukerak jatorrizkoak ezabatzen ditu kopiatu ondoren, eta horrek kopia mugimendu bihurtzen du.

Modua eta aukerak Navigator utzi arte gogoratzen dira.

### Exekutatzen ari den bitartean

Aurrerapen-koadroak abiadura eta geratzen den denbora erakusten ditu. *Atzealdea* aukerak kopia alde batera
bidaltzen du lanean jarraitu ahal izateko: ehunekoa agertzen da menu-barran, eta gainean klik eginez koadroa
itzultzen da. Kopiak galderarik duenean urrun dagoen bitartean, ehunekoak `?` bat erakusten du eta zure zain
gelditzen da. *Gelditu* aukerak galdetzen du kopia bertan behera utzi aurretik.

Kopiatu diren fitxategiek marka galtzen dute; saltatu direnek mantentzen dute.

`Ctrl+Z`-k kopia atzera egiten du; ikus [Desegin](#desegin).

## Sortu karpeta bat

`F7`-k karpeta bat sortzen du panel aktiboan. Idatzi `a/b/c` bezalako bide bat bidean dauden karpeta guztiak
sortzeko, edo `;` bidez bereizitako hainbat izen hainbat sortzeko.

![Sortu karpeta koadroa, izenerako lerro batekin](shots/make-directory.svg)

## Berrizendatze azkarra

`Shift+F6`-k, edo *Fitxategia > Berrizendatze-tresnak > Berrizendatze azkarra* aukerak, kurtsorearen azpiko
fitxategiaren izen berria eskatzen du lauki txiki batean. Fitxategi bat dagoen tokian berrizendatzen du; fitxategi
bat mugitzeko, edo hainbat maskara batekin berrizendatzeko, erabili `F6`.

## Berrizendatze anitza

`Alt+A`-k, edo *Fitxategia > Berrizendatze-tresnak > Berrizendatze anitza* aukerak, markatutako fitxategiak eredu
bakar batekin berrizendatzen ditu. Beheko erdiko zerrendak izen berri guztiak erakusten ditu ezer egin aurretik, eta
azpiko lerroak zer dagoen gaizki esaten du izen bat erabili ezin denean: izen hutsa, `/` duen izena, bi fitxategiri
izen bera ematea, edo hartuta dagoen izen bat.

![Berrizendatze anitza koadroa: maskarak, bilatu eta ordezkatu, aukerak, zenbakigailua, eta izen zahar eta berrien zerrenda](shots/multi-rename.svg)

Izen berri bat hiru urratsetan egiten da.

**Maskarak.** *Izen-maskara* aukerak izena eraikitzen du eta *Luzapen-maskara* aukerak luzapena. Testua dagoen
bezala hartzen da, eta kortxete artean dagoen leku-marka ordezkatu egiten da:

| Leku-marka | Zeren ordez dagoen |
|---|---|
| `[N]` | Izen zaharra luzapenik gabe |
| `[N3]` | Bere hirugarren karakterea |
| `[N2-5]` | Bere bigarren eta bosgarren arteko karaktereak |
| `[N2-]` | Bigarrenetik aurrera |
| `[N2,4]` | Bigarrenetik hasita lau karaktere |
| `[N-3-]` | Azken hiru karaktereak |
| `[E]` | Luzapen zaharra, modu berean moztuta |
| `[P]` | Fitxategia dagoen karpetaren izena, modu berean moztuta |
| `[C]` | Zenbakigailu bat, *Zenbakia*, *Urratsa* eta *Digituak* aukeretatik |
| `[C10+5:3]` | 10ean hasten den, 5eko urratsak egiten dituen eta hiru digitu dituen zenbakigailua: 010, 015, 020 |
| `[Y]` `[M]` `[D]` `[h]` `[m]` `[s]` | Fitxategiaren aldatze-data eta -ordua |
| `[[]` `[]]` | `[` bat eta `]` bat |

Luzapen-maskara hutsak izena punturik gabe uzten du.

**Bilatu eta ordezkatu.** *Bilatu* eta *Ordezkoa* aukerek maskarek egindako izen osoaren gainean lan egiten dute.

- *Espresio erregularra* aukerak bilaketa espresio erregular gisa hartzen du; orduan ordezkoak `\1` erabil dezake
  talde bat adierazteko.
- *Maiuskulak bereizi* aukerak letra larriak eta xeheak bereizten ditu.
- *1. bat-etortzea soilik* aukerak izen bakoitzean bat-etortze bakarra ordezkatzen du, ez guztiak.

**Maiuskulak eta minuskulak.** *Aldatu gabe*, *minuskulak*, *MAIUSKULAK*, *Hitz Bakoitza* edo *Lehena soilik*.

*Garbitu izenak* aukerak izenak konpontzen ditu hiru urratsen aurretik: UTF-8 ez diren byteak aukeratzen duzun
*Kode-orria* erabiliz irakurtzen dira, kontrol-karaktereak `_` bihurtzen dira, eta karpeta batean maiuskula-xehetan
soilik bereizten diren izenak zenbakitzen dira.

Izena berdin ateratzen zaion fitxategi bat bere horretan uzten da. Fitxategien artean trukatzen diren izenak, `a`
`b` bihurtu eta `b` `a` bihurtu, ongi berrizendatzen dira.

### Garbitu behar duten izenak

*Fitxategia > Berrizendatze-tresnak > Hautatu izen okerrak* aukerak panelean *Garbitu izenak* aukerak aldatuko
lukeen izena duten fitxategi guztiak markatzen ditu: UTF-8 baliozkoa ez den izena, Unicode forma deskonposatuan
idatzitakoa, kontrol-karaktere bat duena, eta beste batetik maiuskulen bidez soilik bereizten diren izenak.
Ondoren, *Garbitu izenak* markatuta duen `Alt+A`-k berrizendatzen ditu.

## Ezabatu

`F8`-k, edo `Del`-ek komando-lerroa hutsik dagoenean, hautapena ezabatzen du galdetu ondoren. `Shift+F8`-k,
`Shift+Del`-ek edo *Fitxategia > Ezabatu fitxategi bakarra* aukerak kurtsorearen azpiko fitxategia ezabatzen du,
zer markatuta dagoen axola gabe.

![Ezabatu koadroa, fitxategi bat ezabatu nahi den galdetzen, Azpikoak aukerarekin](shots/erase.svg)

- *Azpikoak* aukerak karpetak barruan dagoen guztiarekin ezabatzen ditu, bakoitzari buruz galdetu gabe.
- *Eraman zakarrontzira* [Zakarrontzia](drives.md#zakarrontzia) erabiltzen ari denean agertzen da. Desmarkatuta,
  fitxategiak betiko ezabatzen dira.

*Azpikoak* gabe, hutsik ez dagoen karpeta bati buruz eta idatzi ezin dituzun fitxategiei buruz galdetzen zaizu;
galdera bakoitza gainerako guztientzat erantzun daiteke. Zer galdera egiten diren erabakitzeko, ezarpenen
[Berrespenak](settings.md#berrespenak) orria erabili.

Ezabatze luze bat atzealdera bidal daiteke, kopia bat bezala.

## Desegin

`Ctrl+Z`-k, edo *Fitxategia > Desegin fitxategi-eragiketa* aukerak, azken fitxategi-eragiketa atzera egiten du, eta
berriro sakatuta aurrekoa, berrogeita hamarrera arte. Zer egingo duen esaten du eta lehenik galdetzen du.

| Eragiketa | Zer egiten duen Desegin-ek |
|---|---|
| Kopia bat, `F5` edo itsatsi bat | Kopiak egindakoa kentzen du, baina geroztik ezerk aldatu ez dituen fitxategiak bakarrik: diskoan Zakarrontzira, beste tokietan betiko |
| Mugimendu bat, `F6` edo ebaki eta itsatsi bat | Fitxategiak atzera mugitzen ditu |
| Berrizendatze bat, `F6`, `Alt+F6`, `Shift+F6` edo `Alt+A` | Izen zaharrak itzultzen ditu |
| [Zakarrontzira](drives.md#zakarrontzia) ezabatzea | Fitxategiak Zakarrontzitik leheneratzen ditu |
| `F7`-ren karpeta berria | Kentzen du, oraindik hutsik badago |

Kopia edo mugimendu batek ordezkatu duen fitxategia betiko galdu da, eta galderak zenbat izan diren esaten du.
Betiko ezabatzea, atributuak eta estekak ezin dira atzera egin, ezta artxibo batera edo artxibo batetik egindako
kopia edo mugimendu bat ere. Eragiketen zerrenda Navigator utzi arte irauten du eta fitxategi-kudeatzailearen
leiho guztiek partekatzen dute. Komando-lerroak testua duen bitartean, `Ctrl+Z` komando-lerroarentzat uzten da.

## Fitxategi-atributuak

`Alt+E`-k hautapenaren atributuak aldatzen ditu. Aldatzen duzuna bakarrik aplikatzen da, beraz beste alderdietan
desberdinak diren fitxategiek desberdintasunak mantentzen dituzte. *Azpikoak* aukerak aldaketa karpeten barruko
guztiari ere aplikatzen dio.

![Fitxategi-atributuak koadroa Modua orrian: baimen-bitak, modu oktala, erabiltzailea, taldea eta data](shots/file-attributes.svg)

- *Modua* aukerak baimenak ditu: irakurtzeko, idazteko eta exekutatzeko sareta jabearentzat, taldearentzat eta
  besteentzat, zenbaki oktal bera, jabea eta taldea, eta data eta ordua. Saretan `R`, `W` eta `X` aukerek errenkada
  oso bat markatzen dute.
- *ACL* aukerak moduaz gain dauden sarbide-kontroleko sarrerak zerrendatzen ditu, eta gehitu, editatu eta
  kendu egiten ditu.
- *Xattrs* aukerak atributu hedatuak zerrendatzen ditu.
- *Banderak* aukerak fitxategi-sistemaren banderak ditu, hala nola aldaezina eta erantsi-soilik.

`?` erakusten duen koadro batek fitxategiak han desberdinak direla esan nahi du; utzi bere horretan fitxategi
bakoitza dagoen bezala mantentzeko.

### ACL sarrerak

*ACL* orriko *Gehitu* eta *Editatu* aukerek sarrera bat irekitzen dute. *Mota* aukerak erabiltzaile bat ala talde
bat izendatzen duen esaten du, *Izena* aukerak zein den hautatzen du, eta *Baimenak* dira *Irakurri*, *Idatzi* eta
*Exek*. *Lehenetsia, berriek heredatzen dute* aukerak karpeta baten sarrera lehenetsi egiten du: karpeta barruan
sortzen dena horren oinordeko da.

### Atributu hedatuak

*Xattrs* orriko *Gehitu* eta *Editatu* aukerek atributu bat irekitzen dute, bere *Izena* eta *Balioa*. Balio bat
testua da, edo `0x` eta ondoren digitu hexadezimalak, edo `0s` eta ondoren base64. Balioaren inguruko komatxoek
testu gisa mantentzen dute.

## Estekak

`Shift+F5`-ek hautapenaren estekak sortzen ditu izendatzen duzun karpetan.

![Sortu esteka koadroa: esteka non jartzen den, sinbolikoa edo gogorra, eta Esteka erlatiboa aukera](shots/links.svg)

- *Esteka sinbolikoa* aukerak jatorrizkoaren bidea duen fitxategi txiki bat sortzen du. Karpeta batera seinala
  dezake, eta beste disko batera ere.
- *Esteka gogorra* aukerak fitxategi bati bigarren izen bat ematen dio. Fitxategientzat bakarrik funtzionatzen du,
  eta fitxategi-sistema berean bakarrik.
- *Esteka erlatiboa* aukerak bidea estekarekiko erlatibo idazten du, esteka eta jatorrizkoa elkarrekin mugi
  daitezen. Esteka sinbolikoei bakarrik aplikatzen zaie.

*Fitxategia > Estekak* menuak gehiago ditu: esteka bat nora seinalatzen duen editatzea, estekak erlatibo edo
absolutu bihurtzea, esteka hautsiak markatzea, eta esteka gogorra duen fitxategiak dituen izen guztiak erakustea.

### Estekek nora seinalatzen duten aldatzea

*Fitxategia > Estekak > Editatu estekaren helburua* aukerak hautatutako esteka sinbolikoak aldatzen ditu.

- Esteka bat hautatuta, lerro batek bere helburua dauka editatzeko. *Esteka erlatiboa* aukerak helburu berria
  estekarekiko erlatibo idazten du.
- Hainbat hautatuta, *Bilatu* eta *Ordezkoa* aukerek helburu guztien zati bera aldatzen dute, eta hori da mugitu den
  zuhaitz batek behar duena.

*Egin erlatibo* eta *Egin absolutu* aukerek hautatutako esteka bakoitzaren helburua beste modura berridazten dute,
fitxategi bera helduta. *Hautatu esteka hautsiak* aukerak panelean inora seinalatzen ez duten esteka guztiak
markatzen ditu: ikonorik erakusten ez denean zerrendan `!` batekin markatutakoak.

### Fitxategi baten izen guztiak

Esteka gogorrak dituen fitxategi batek hainbat izen ditu, agian karpeta desberdinetan. *Fitxategia > Estekak >
Erakutsi esteka gogorrak* aukerak kurtsorearen azpiko fitxategiak bere fitxategi-sisteman dituen izen guztiak
aurkitzen ditu eta panelean zerrendatzen ditu, [Bilatu fitxategia](panels.md#bilatu-fitxategia) aukerak aurkitutakoa
zerrendatzen duen bezala; `..` gainean `Enter` sakatuta itzultzen da. Irakurri ezin dituzun karpetak saltatzen dira,
beraz fitxategiak dituen baino izen gutxiago aurki daitezke. Ikuspegi xehatuko *Estekak* zutabeak fitxategi batek
zenbat izen dituen erakusten du.

## Zatitu eta batu

*Fitxategia > Zatitu/batu* aukerak kurtsorearen azpiko fitxategiaren gainean lan egiten du, eta fitxategiaren
izenak erabakitzen du bietatik zein egiten duen.

### Zatitzea

Edozein fitxategi arrunt `IZENA.001`, `IZENA.002` eta horrela jarraitzen duten zatietan zatitzen da, izendatzen
duzun karpetan.

![Zatitu fitxategia koadroa: zatiak non joaten diren, zati baten tamaina, eta kontrol-fitxategiaren aukera](shots/split.svg)

- *Zati-tamaina* zati bakoitzaren tamaina da: byte kopuru bat, edo zenbaki bat eta ondoren `K`, `M` edo `G`, hala
  nola `100M` edo `1.44M`.
- *Idatzi kontrol-fitxategia (.crc)* aukerak `IZENA.crc` ere idazten du, fitxategiaren izena, tamaina eta
  kontrol-batura dituena. Horrekin, batutako fitxategia egiazta daiteke.

Zati bat baino handiagoa ez den fitxategi bat ez da zatitzen. Total Commander, Double Commander eta 7-Zip-ek zati
hauek bat ditzakete.

### Batzea

Multzo bateko zati batean (`IZENA.001`) edo `IZENA.crc` fitxategian, komandoak fitxategia berriro osatzen du
izendatzen duzun karpetan. Zatiak ordenan irakurtzen ditu bat falta den arte. `.crc` fitxategi batekin, emaitza
ere egiaztatzen du; kontrol-baturak ez badu bat egiten, fitxategia gordetzen da eta jakinarazten zaizu.

## UU kodetzea eta deskodetzea

UU kodetzeak edozein fitxategi testu arrunt bihurtzen du, testua bakarrik onartzen duten tokietara bidal
daitekeena.

### Kodetzea

`Ctrl+F7`-k kurtsorearen azpiko fitxategia `IZENA.uue` fitxategian kodetzen du. Fitxategi handi bat ataletan
idazten da, fitxategi bat atal bakoitzeko.

![UU kodetzea koadroa: idatzi beharreko fitxategia, aurrizkiak, kontrol-maila, atal bakoitzeko lerroak eta lerro-amaierak](shots/uu-encode.svg)

- *Aurrizkiak* aukerak datuen aurretik lerroak gehitzen ditu: fitxategiaren data eta ordua, erabilitako
  karaktere-taula eta estatistikak.
- *Kontrol-maila* aukerak kontrol-baturak gehitzen ditu, hondatzea deskodetzean aurki dadin: bat ere ez, fitxategi
  osoarena, atal bakoitzarena, lerro bakoitzarena, edo 64 biteko kontrol-batura.
- *Lerroak ataleko* da datu-lerro zenbat sartzen diren atal batean.
- *Fitxategi-formatua* aukerak lerroak nola amaitzen diren aukeratzen du: DOS-en bezala edo UNIX-en bezala.

### Deskodetzea

`Ctrl+F8`-k kurtsorearen azpiko fitxategia deskodetzen du izendatzen duzun karpetan. Fitxategi batek kodetutako
hainbat fitxategi eta haien atalak izan ditzake edozein ordenatan.

- *Egiaztatu daudenak* aukerak galdetzen du lehendik dagoen fitxategi bat ordezkatu aurretik.
- *Erakutsi errore-mezuak* aukerak datuetan aurkitutako errore bakoitza erakusten du.
- *Gorde hondatuak* aukerak fitxategi bat idazten du datuak hondatuta egon arren.

## Kontrol-baturak

Kontrol-batura zerrenda batek fitxategi bakoitzaren laburpen bat du, fitxategiak geroago hondatuta edo aldatuta
dauden egiazta daitezen.

![Kalkulatu kontrol-baturak koadroa: bost algoritmo, zerrenda bat edo fitxategi bakoitzeko zerrenda bat, eta zerrendaren izena](shots/checksums.svg)

*Fitxategia > Kodeketa > Kontrol-baturak > Kalkulatu* aukerak markatutako fitxategiak eta markatutako karpeta
baten barruko guztia hash-eatzen ditu.

- *Algoritmoa* da *MD5*, *SHA-1*, *SHA-256*, *SHA-512* edo *BLAKE2b*.
- *Zerrenda bat denentzat* aukerak zerrenda bakarra idazten du, *Zerrenda-fitx* lerroan izendatua. *Bakoitzak bere
  zerrenda* aukerak zerrenda bat idazten du fitxategi bakoitzaren ondoan.

*Egiaztatu* aukerak markatutako zerrendak, edo kurtsorearen azpikoa, irakurtzen ditu, haiek izendatzen
dituzten fitxategiak berriro hash-eatzen ditu eta zenbat bat etorri diren jakinarazten du. Bat etorri ez diren edo
falta diren fitxategiak *Arazoak* azpian zerrendatzen dira.

Zerrendak `md5sum`-ek, `sha256sum`-ek eta haien senideek idazten eta egiaztatzen dituztenak dira, beraz alde
bakoitzak bestearenak egiazta ditzake. Zerrenda baten algoritmoa bere izenak adierazten du, hala nola
`.sha256sum`, `.sha256` edo `SHA256SUMS`, eta bestela bere laburpenen luzerak.

## Zifratzea

*Fitxategia > Kodeketa > Zifratzea* aukerak fitxategiak zifratzen eta deszifratzen ditu GnuPG-rekin (`gpg`) edo
`age`-rekin. Instalatu gabeko programa bat grisez agertzen da.

![Zifratu fitxategiak koadroa: programa, pasaesaldi bat edo hartzaileen gakoak, eta bi aukera](shots/encryption.svg)

*Zifratu* aukerak markatutako fitxategien eta markatutako karpeta baten barruko guztiaren gainean lan egiten du.
Fitxategi bakoitza bere ondoan idazten da `IZENA.gpg` edo `IZENA.age` gisa.

- *Programa* da *GnuPG (gpg)* edo *age*.
- *Nori zifratu*: *Pasaesaldia* bati, birritan idatzia, edo *Hartzaileen gakoak* aukerari. Hartzaileak zuriuneekin
  bereizten dira: gakoen IDak edo hatz-markak gpg-rentzat, gakoak edo gako-fitxategiak age-rentzat. *Gakoak...*
  aukerak gpg-ren gakoen artean hautatzen du.
- *ASCII armadura* aukerak zifratutako fitxategiak testu gisa idazten ditu; gpg-k `IZENA.asc` izena ematen die.
- *Ezabatu jatorrizkoak* aukerak fitxategi bakoitza kentzen du bere kopia zifratua idatzi ondoren.

*Deszifratu* aukerak markatutako fitxategi zifratuen gainean lan egiten du, edo kurtsorearen azpikoaren gainean, eta
bakoitza bere ondoan idazten du amaierarik gabeko izenarekin. Pasaesaldia fitxategi batek behar duenean bakarrik
eskatzen da, eta behin guztientzat.

## Bihurtu testua

*Fitxategia > Kodeketa > Bihurtu testua* aukerak markatutako testu-fitxategiak, edo kurtsorearen azpikoa, beste
kodeketa batean edo beste lerro-amaiera batzuekin berridazten ditu. Fitxategi bakoitza dagoen tokian aldatzen da.

![Bihurtu testu-fitxategiak koadroa: idatzi beharreko kodeketa, beste fitxategiak nola irakurri, eta lerro-amaierak](shots/convert-text.svg)

- *Kodeketa* da fitxategiak idazten diren kodeketa.
- *Irakurri ez-UTF-8 honela* da UTF-8 ez den eta byte-ordenaren markarik ez duen fitxategi baterako suposatzen den
  kodeketa. Bat ere hautatu gabe, fitxategi hori bere horretan uzten da.
- *Lerro-amaierak*: *Lerro bakoitzarena*, *LF (Unix)*, *CRLF (DOS, Windows)* edo *CR (Mac klasikoa)*.
- *Gorde orduak* aukerak berridatzitako fitxategi bakoitzari zeukan ordua ematen dio.

Bitarra dirudien fitxategi bat, hautatutako kodeketak bere testua idatzi ezin duena, eta fitxategi oso handi bat
bere horretan uzten dira, eta zergatik jakinarazten zaizu. Aldatu gabe geratuko litzatekeen fitxategi bat ez da
idazten.

## Ireki honekin

*Fitxategia > Ireki honekin* aukerak kurtsorearen azpiko fitxategia mahaigaineko aplikazioetako batean irekitzen du,
bere mota kudeatzen dutenen zerrenda batetik hautatuta, ohikoena lehenik.

- *Beste aplikazioak* aukerak instalatuta dauden gainerako aplikazio guztiak zerrendatzen ditu.
- *Ezarri lehenetsi* aukerak aurrerantzean mota hori zein aplikaziotan irekitzen den hautatzen du, eta ez du ezer
  irekitzen.
- *Komandoa...* aukerak zure komando-lerro bat eskatzen du. Bertako `!.!`-k fitxategia adierazten du; hori gabe
  fitxategiaren izena amaieran jartzen da. Komandoa kontsolan exekutatzen da, eta luzapen bakoitzak erabilitako
  komandoen historia gordetzen du.

Mahaigaineko `gio` edo KDE-ren tresnak behar ditu; ikus *Mahaigainaren integrazioa* ezarpenen
[Komunikazioak](settings.md#komunikazioak) orrian. Zerbitzari bateko fitxategi bat lehenik ekartzen da. Aplikazio
batek aldatzen duena ez da atzera bidaltzen; *Komandoa...* aukerak aldatzen duena bai, komandoa amaitzen denean.

`extensions.ini` fitxategiko inongo sarrerak hartzen ez duen fitxategi baten gainean `Enter` sakatzeak ere
mahaigaineko aplikazioan irekitzen du, ezarpenen [Fitxategi-panelak](settings.md#fitxategi-panelak) orrian *Beste
fitxategiak mahaigainera* markatuta dagoen bitartean.

## Inprimatu

`Ctrl+F9`-k, edo *Fitxategia > Inprimatu* aukerak, hautatutako fitxategiak inprimatzen ditu galdetu ondoren.
Sistemaren inprimagailura doaz `lp` bidez, edo `lpr` bidez `lp` ez dagoen tokian, eta horiek `$PRINTER`
inprimagailuan edo lehenetsian inprimatzen dute. Karpetak saltatzen dira, eta fitxategi bakoitzaren marka kentzen
da inprimagailura joan denean. Editoreak bere testua `F8`-rekin inprimatzen du.
