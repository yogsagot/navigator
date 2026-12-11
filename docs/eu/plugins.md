# Osagarriak

Osagarri bat Navigatorren egileez beste norbaitek idatzitako kodea da, Navigatorrek abiaraztean kargatzen duena.
Osagarri batek komandoak, menu-sarrerak, leihoak, ezarpenak, panel-zutabeak, konexioak eta artxibo-formatuak gehi
ditzake, edo eragiketa bat ukatu (osagarri batek, adibidez, fitxategi jakin batzuk ezabatzea galaraz dezake).
Osagarriak ez dira DOS Navigatorren zati, hark ez baitzuen bat ere.

**Osagarri bat zure eskubideekin exekutatzen da**: zuk irakur eta alda dezakezun guztia irakur eta alda dezake.
Instalatu osagarriak katalogotik, zeinaren osagarriak norbaitek irakurri baititu, edo konfiantza diezun jendearenak.

Osagarrietako aldaketa oro Navigator hurrengoz abiaraztean jartzen da indarrean. Navigatorrek ez du inoiz
osagarririk kargatzen edo deskargatzen martxan dagoen bitartean.

## Non gehitzen dituzten osagarriek gauzak menuetan

Osagarriek ez dituzte Navigatorren menuak luzatzen. Jokoak `≡ > Jokoak` menuan daude, eta horrek *Jokoa*
sarreraren lekua hartzen du joko-osagarri bat instalatzen den unetik, Navigatorren joko propioa lehena dela.
Osagarri batek beste menu batean gehitzen duena menu horren *Osagarriak* azpimenuan dago (`Tresnak > Osagarriak`,
`Diskoa > Osagarriak`), eskuineko klikaren menu batean gehitzen duena menu horren *Osagarriak* azpimenuan dagoen
bezala. Bakoitza osagarriren batek zerbait jarri duenean bakarrik agertzen da.

[Navigatorren osagarri propioetako](#navigatorren-osagarri-propioak) bat bihurtu aurretik Navigatorren zati zen
funtzio batek bere leku zaharra gordetzen du: *Fitxategia > Proiektuak*, *Fitxategia > Kodeketa > Zifratzea*,
*Editorea > Aukerak > Aurrebista zatitua*,
*Editorea > Hizkuntza-zerbitzaria*,
*Diskoa > Karpeten tamainak*, eta *Tresnak > Esteka* eta *Tresnak > Urruneko shell-a* menuetako sarrerak.

## Navigatorren osagarri propioak

Navigatorren egileek idazten dituzte osagarri hauek ere, baina ez dira Navigatorren paketeen zati: instalatu bat
[katalogotik](#katalogoa) edo `nav plugin install ID` komandoarekin. Instalatu ondoren, haren eskuliburua Laguntzaren
aurkibidearen amaieran agertzen da, *Osagarriak* atalean.

| Osagarria | Zer gehitzen duen |
|---|---|
| `ftp`, `smb`, `s3`, `rclone` | FTP eta FTPS zerbitzariak, Windows eta Samba partekatzeak, Amazon S3 eta biltegiratze bateragarriak, eta rclone-k dituen urruneko guztiak |
| `containers`, `k8s` | Docker eta Podman edukiontziak, Android gailuak adb bidez, Kubernetes pod-ak |
| `documents` | reStructuredText, PDF, EPUB, Word, OpenDocument eta beste batzuk, `F3` teklak orri gisa erakutsiak |
| `encryption` | *Fitxategia > Kodeketa > Zifratzea*, GnuPG edo age erabiliz |
| `dirsizes` | *Diskoa > Karpeten tamainak*: karpeta baten azpian lekua zerk hartzen duen |
| `preview` | *Editorea > Aukerak > Aurrebista zatitua*: Erakutsi Markdown edo HTML testua landuta bere ondoan |
| `lsp` | *Editorea > Hizkuntza-zerbitzaria*: Ireki testua lsp.ini-k horretarako izendatzen duen hizkuntza-zerbitzarian |
| `api` | *Tresnak > Osagarriak > API bezeroa*: Brunok bezala bidali eta gordetako HTTP eskaerak, inguruneekin eta historiarekin; Postman, OpenAPI eta cURL inportazioak |
| `irc` | *Tresnak > Osagarriak > IRC bezeroa*: IRC mIRCek bezala, fitxa bat kanal eta elkarrizketa pribatu bakoitzeko, egunkariekin eta DCC fitxategi-transferentziekin |
| `projects` | *Fitxategia > Proiektuak*: karpeta baten zuhaitza editorearen ondoan, bere fitxategiak fitxetan |
| `processes`, `services` | Prozesuen zerrenda eta sistemaren monitorea; sistemaren zerbitzuak |
| `git`, `vcs` | git-en egunkaria, commit-ak eta adarrak; egoera-letrak git, Mercurial, Subversion eta Jujutsu-rentzat |

Katalogoak gainerakoak zerrendatzen ditu: babeskopiak, argazki-uneak, kutxa gotorrak, etiketak, argazkiak, musika,
PDF tresnak, musika-erreproduzigailu bat, cron lanak, web bidezko partekatze bat, laguntzaile bat eta jokoak.

## Osagarrien koadroa

`Aukerak > Osagarriak` aukerak osagarri guztiak zerrendatzen ditu, bakoitzaren bertsioarekin eta egoerarekin:

| Egoera | Zer esan nahi duen |
|---|---|
| Martxan | Kargatuta eta lanean |
| Desaktibatuta | Desgaituta; Navigatorrek ez du kargatzen |
| Huts egin du | Errore bat sortu zuen kargatzean edo abiaraztean, eta kanpoan utzi zen. Zerrendaren azpiko lerroek zergatia esaten dute lehenik; [`Zergatik`](#osagarri-batek-huts-egiten-duenean) botoiak txosten osoa erakusten du |
| Ez Navigator honetarako | Navigatorren edo bere osagarri-interfazearen beste bertsio baterako idatzi zen, eta ez da kargatzen |
| Berrabiaraztean piztu, Berrabiaraztean itzali, Berrabiaraztean kendu, *bertsioa* berrabiaraztean | Navigator berriro abiarazi arte itxaroten duen aldaketa bat |

Zerrendaren azpiko lerroak kurtsorearen azpiko osagarriari buruzkoak dira: zergatik huts egin duen edo kanpoan utzi
den, hala gertatu bada, ondoren bere deskribapena, kategoria eta etiketak, eta ondoren nondik datorren: Navigatorrek
instalatua, pip-ekin instalatua, edo `navigator.ini` fitxategiaren ondoko `plugins/` barruko karpeta bat.

| Botoia | Zer egiten duen |
|---|---|
| Gaitu, Desgaitu | Osagarria pizten edo itzaltzen du hurrengo abiaraztetik aurrera. `navigator.ini` fitxategian idazten da, `[plugins]` atalean |
| Kendu | Navigatorrek instalatutako osagarri bat kentzen du, eta galdetzen du bere ezarpenak, datu-baseko bere taulak eta bere fitxategiak ere kendu behar diren. pip-ekin instalatutako osagarri bat pip-ekin kentzen da; `plugins/` barrukoa bere karpeta ezabatuz |
| Instalatu | Osagarri bat instalatzen du fitxategi batetik edo helbide batetik (ikus behean) |
| Katalogoa | [Katalogoa](#katalogoa) irekitzen du |
| Ezarpenak | Osagarriaren orria irekitzen du `Aukerak > Ezarpenak` barruan, orri hori duen osagarri bat martxan badago |
| Zergatik | Huts egin duen edo kanpoan utzi den osagarri baterako: [zergatik](#osagarri-batek-huts-egiten-duenean), osorik |
| Berrabiarazi | Navigator berriro abiarazten du, mahaigaineko leihoak mantenduz, aldaketak indarrean jar daitezen. Gorde gabeko testuei eta atzeko planoko lanari buruz galdetzen du, irtetean bezala |
| Itxi | Koadroa ixten du. Botoiek egindakoa gordetzen da |

## Osagarri batek huts egiten duenean

`Zergatik` botoiak koadro bat irekitzen du osagarriak huts egin duen arrazoiarekin eta, haren azpian, Navigatorrek
`errors.log` fitxategian (bere datu-basearen ondoan) idatzitako txostenarekin, osagarriak errore bat sortu zuenean
inportatzen, erregistratzen edo abiarazten ari zela: errorea eta hura etorri den kode-lerroak, azken lerroa errorea
bera dela. `Kopiatu` botoiak arrazoia eta txostena arbelean jartzen ditu, osagarria mantentzen duenari bidaltzeko.
Bere kodearen ezer exekutatu aurretik kanpoan utzitako osagarri batek (bere `plugin.toml` ezin izan zen irakurri,
edo beste Navigator baterako da) ez du txostenik: arrazoia da dagoen guztia.

Ohiko arrazoiak:

| Arrazoia | Zer egin |
|---|---|
| `loading: ModuleNotFoundError: No module named ...` | Osagarriak instalatuta ez dagoen liburutegi bat behar du. Berrinstalatu katalogotik, behar duena instalatzen baitu, edo instalatu liburutegia |
| `... is not an installed package` | Sarrera-puntu batek Python-ek aurkitzen ez duen pakete bat izendatzen du: pip-ekin kendu baina guztiz kendu gabeko osagarri bat. Berrinstalatu edo kendu pip-ekin |
| `... has the id` | Bi osagarrik id bera dute; aurkitutako lehena kargatzen da eta bestea kanpoan uzten da |

## Katalogoa

`Katalogoa` botoiak osagarrien indizea irakurtzen du, Navigatorren mantentzaileek irakurri dituzten osagarrien
zerrenda, eta pantailak uzten duen bezain sareta handian erakusten ditu. Idatzi `Bilatu` eremuan (edo idatzi
zuzenean saretan) idatzitako hitz guztiak izenean, deskribapenean edo etiketetan dituzten osagarriak bakarrik
uzteko. `Kategoria` eremuak mota bateko osagarriak uzten ditu: fitxategiak eta unitateak, ikustaileak eta
dokumentuak, garapena, sistema, multimedia, produktibitatea, AA, jokoak, edo denak. Errenkada bakoitzak hau
erakusten du:

| Zutabea | Zer erakusten duen |
|---|---|
| Egoera | *Instalatuta*, *Eguneraketa* (zurea baino bertsio berriagoa atera da), *Ez dago erabilgarri* (bertsio bat ere ez da egokia Navigator, Python edo ordenagailu honetarako), edo ezer ez: instalatu gabe |
| Plugina, Izena | Osagarriaren id-a eta bere izena |
| Kategoria | Zer motatako osagarria den (pantaila nahikoa zabalean; bestela saretaren azpian erakusten da) |
| Azkena | Navigator, Python eta ordenagailu honetarako egokia den bertsio berriena |
| Instalatuta | Zuk duzun bertsioa, baldin badaukazu |
| Deskribapena | Zer egiten duen (pantaila nahikoa zabalean; bestela saretaren azpian erakusten da) |

Instalatutako osagarriak zerrendaren nabarmentze-kolorean marrazten dira, eguneraketak lodiz, eta erabilgarri ez
daudenak ahul. Egin klik zutabe baten izenburuan haren arabera ordenatzeko, eta berriro alderantzikatzeko. Saretaren
gaineko lerroak zerrendatutako osagarriak zenbatzen ditu, zenbat dauden instalatuta eta zenbatek duten eguneraketa.
Saretaren azpian kurtsoreko osagarriaren deskribapena, kategoria eta etiketak daude, eta hartatik instalatuta
dagoena.

Ondoko botoiak zer egingo duen esaten du: `Instalatu` botoiak bertsio egoki berriena instalatzen du, `Eguneratu`
botoiak zure bertsioa harekin ordezkatzen du, eta `Instalatuta` dio (eta ez du ezer egiten) azkena daukazunean.
Errenkada batean klik bikoitza eginez, edo haren gainean `Enter` sakatuz, gauza bera egiten da. Katalogoa irekita
geratzen da, eta bere errenkada *Instalatuta* bihurtzen da, hurrengo osagarrira pasa zaitezen. Goiko `Eguneratu
denak` botoiak eguneraketa duen osagarri oro eguneratzen du, bata bestearen atzetik aurrerapen-barra baten azpian;
`Utzi` botoiak gelditu egiten du instalatzen ari den osagarria amaitzen denean, eta huts egiten duen osagarri bat
amaieran adierazten da, gainerakoak eguneratzen diren bitartean. Instalatutakoa Navigatorren hurrengo abiaraztetik
aurrera exekutatzen da: katalogoa ixteak Osagarrien koadrora itzultzen du, eta han `Berrabiarazi` botoiak egiten du.

Osagarri bakoitza eta behar duen liburutegi bakoitza deskargatu eta indizeak ematen duen kontroleko baturarekin
egiaztatzen da; desberdina den fitxategia ukatu egiten da. Indizea sinatuta dago, eta Navigatorrek sinadura
egiaztatzen du `gpg` instalatuta dagoenean. Katalogoaren beheko lerroak indizea egiaztatu gabe dagoela dioenean,
Navigatorrek ezin izan du egiaztatu, eta konexio seguruaz eta kontroleko baturez fidatzen da.

## Fitxategi batetik instalatzea

`Instalatu` botoiak osagarri baten wheel-a (`.whl` fitxategi bat), bere paketearen `.zip` bat, edo horietako baten
`https://` helbide bat eskatzen du. Inork ez du horrela instalatutako osagarririk berrikusi, beraz Navigatorrek
galdetu egiten du instalatu aurretik.

## Komando-lerrotik

`nav plugin` komandoak gauza bera egiten du Navigator ireki gabe:

```
nav plugin list                    osagarri guztiak eta haien egoera
nav plugin search WORDS            hitz horiek dituzten katalogoko osagarriak (--category ID: mota batekoak)
nav plugin install NAME            katalogoko osagarri bat (NAME==VERSION bertsio jakin baterako)
nav plugin install FILE.whl        fitxategi bateko edo https:// helbide bateko osagarri bat, galdetu ondoren
nav plugin update                  katalogoak instalatutakoaren bertsio berriagoak
nav plugin disable NAME            eta enable
nav plugin remove NAME             --purge aukerak bere ezarpenak, taulak eta fitxategiak ere kentzen ditu
nav plugin info NAME               osagarriak bere buruaz dioena, eta non dagoen
```

`nav --no-plugins` komandoak Navigator osagarririk gabe abiarazten du, eta horrek laguntzen du osagarri batek
Navigator lan egitea galarazten duenean.

## Non gordetzen diren osagarriak

Navigatorrek instalatzen dituen osagarriak `~/.local/share/navigator/plugins/` karpetan gordetzen ditu
(`$XDG_DATA_HOME` azpian, ezarrita dagoenean), eta osagarri baten fitxategi propioak
`~/.local/share/navigator/plugin-data/` karpetan. Navigatorrek ez du osagarririk kargatzen beste erabiltzaile batek
alda dezakeen karpeta batetik. Osagarri baten laguntza-orriak laguntza honen aurkibide-orrian zerrendatzen dira,
*Osagarriak* atalean.
