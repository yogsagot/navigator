# IRC bezeroa

![IRC sare baten leihoa: fitxa bat haren egoerarentzat, kanal bakoitzarentzat eta elkarrizketa pribatu bakoitzarentzat, kanal baten lerroak kideak ondoan dituela, eta idazteko lerroa](shots/irc-channel.svg)

IRC bezeroak mIRCek bezala hitz egiten du IRCn: leiho bat sare bakoitzeko, fitxa bat sarearen egoerarentzat eta
beste bat kanal bakoitzarentzat eta elkarrizketa pribatu bakoitzarentzat (*query* bat). Kanal baten kideak haren
lerroen ondoan zerrendatzen dira, eta beheko lerroan idazten dena erakutsitako fitxan esaten da, edo exekutatu egiten
da `/command` bat denean. *Tresnak > Osagarriak > IRC bezeroa* menuak hau du:

| Sarrera | Zer egiten duen |
|---|---|
| *Konektatu...* | Gordetako sare bat, edo idatzitako zerbitzari bat (`irc.example.net`, `irc.example.net:6667`, `irc.example.net:+6697`), hartuko den ezizenarekin |
| *Sareak...* | Gordetako sareak: haien zerbitzariak, ezizenak, pasahitzak eta sartzen diren kanalak |
| *Transferentziak* | DCC bidez jaso eta bidalitako fitxategiak, bakoitza noraino iritsi den edo nola amaitu den |

Dagoeneko irekita dagoen sare bat aurrera ekartzen da, berriro ireki beharrean. Atakarik gabe idatzitako zerbitzari
batera TLS bidez konektatzen da 6697 atakan; ataka baten aurreko `+` ikurrak TLS eskatzen du bertan, eta 6697 eta
7000 atakek beti dute.

## IRC leihoa

Fitxak goiko lerroan daude: lehenik sarearen egoera, gero kanalak eta elkarrizketa pribatuak, ireki ziren ordenan.
Zerbait berria duen fitxa markatuta dago; bezeroa jada ez dagoen kanal bat parentesi artean erakusten da. Fitxen
azpiko lerroa kanalaren gaia da, edo egoeran, zerbitzaria eta haren atzerapena.

| Tekla | Zer egiten duen |
|---|---|
| `Enter` | Idatzitakoa esan, edo `/command` exekutatu |
| `Up`, `Down` | Fitxa honetan lehenago idatzitakoa |
| `Tab` | Kurtsorearen aurreko hitza osatu: ezizen bat (azkenak hitz egin dutenak lehenik; lerroaren hasieran `: ` ondoren duela), `#channel` bat edo `/command` bat. Berriro `Tab` sakatuta hurrengoa eskaintzen du |
| `PgUp`, `PgDn` | Lerroak korritu; gora korrituta, iristen dena beheko eskuineko izkinan zenbatzen da |
| `Ctrl+End` | Lerro berrienera itzuli |
| `Ctrl+Tab`, `Ctrl+Shift+Tab` | Hurrengo fitxa, aurrekoa |
| `Alt+1`...`Alt+9` | Zenbaki horretako fitxa |
| `Ctrl+W` | Fitxa itxi: kanaletik irten egiten da, elkarrizketa pribatua ahaztu; egoeran, leihoa ixten da |

Fitxa bakoitzak erdi idatzita utzitakoa gordetzen du. Leihoaren *IRC* menuak hauek ditu: *Sartu...*, *Ireki
elkarrizketa...*, *Ezizena...*, *Kanpoan*, *Kanalen zerrenda*, fitxak, *Elkarrizketa pribatua* eta *Whois ezizena*
zerrendako kurtsorearen azpiko ezizenarentzat, *Berriro konektatu*, *Deskonektatu* eta *Itxi*; zerrendako ezizen
batean `Enter` sakatuz gero, elkarrizketa pribatu bat irekitzen da harekin. Konektatutako leiho bat ixteak lehenik
galdetzen du, eta gero saretik irteten da irteera-mezuarekin.

`/` ikurrarekin hasten ez den lerroa fitxari esaten zaio. Komando hauek bezeroarenak dira; beste edozein idatzi den
bezala bidaltzen zaio zerbitzariari (`/knock #channel` hau da: `KNOCK #channel`), eta `//text` idatzita testua esaten
da, barra eta guzti.

| Komandoa | Zer egiten duen |
|---|---|
| `/join #channel [key]` | Kanal batean sartu (`#` ken daiteke); hainbat, komaz bereizita |
| `/part [#channel] [reason]` | Kanaletik irten |
| `/msg nick text`, `/query nick [text]` | Zerbait pribatuan esan; `/query` haren fitxa irekitzen du |
| `/me text` | Ekintza bat: *\* me agurka ari da* |
| `/notice target text`, `/ctcp nick command` | Ohar bat, CTCP kontsulta bat (`VERSION`, `PING`, `TIME`) |
| `/nick newnick` | Ezizena aldatu |
| `/topic [text]` | Kanalaren gaia erakutsi edo ezarri |
| `/kick nick [reason]`, `/ban nick`, `/kb nick [reason]` | Kanporatu, debekatu (ezizena `nick!*@*` bihurtzen da), biak |
| `/op`, `/deop`, `/voice`, `/devoice nick...` | `@` eta `+` eman edo kendu |
| `/mode [target] modes`, `/invite nick [#channel]` | Moduak; gonbidapen bat |
| `/whois nick`, `/names [#channel]`, `/list [mask]` | Nor den norbait; nor dagoen kanal batean; zerbitzariaren kanalak |
| `/away [text]`, `/back` | Kanpoan mezu batekin, eta itzuli |
| `/dcc send nick [file]`, `/dcc chat nick` | Fitxategi bat bidali, txat bat eskaini (ikus *DCC* behean) |
| `/clear`, `/close` | Fitxa hustu (hemen, ez haren egunkaria); itxi |
| `/quit [reason]` | Saretik irten; leihoa geratu egiten da |
| `/raw line` | Lerro bat zerbitzariari bidali dagoen bezala |

Besteek bidalitako lodiak eta koloreak mIRCek erakusten dituen bezala erakusten dira (*Erakutsi mIRC koloreak*
ezarpenak desaktibatzen ditu). Bidaltzeko, idatzi `%B` lodirako, `%C` eta kolore-zenbaki bat kolorerako (`%C4red`),
`%I` etzana, `%U` azpimarratua, `%R` alderantzizkoa, `%O` denak amaitzeko eta `%%` ehuneko ikurrerako: `Ctrl+B` eta
`Ctrl+K` Navigatorren beraren teklak dira.

Ezizena edo *Nabarmentzeko hitzak* ezarpeneko hitzen bat aipatzen duen lerroa nabarmentze bat da: horrela margotzen
da, haren fitxa markatzen da, terminalaren txirrinak jotzen du, eta terminala aurrean ez dagoen bitartean,
mahaigaineko jakinarazpen batek esaten du. Mezu pribatu bat nabarmentzetzat hartzen da.

## Sareak

*Sareak...* gordetako sareak zerrendatzen ditu, osagarriaren datu-karpetako `networks.toml` fitxategian
(`~/.local/share/navigator/plugin-data/irc/`). *Gehitu...* eta *Editatu...* sare bat irekitzen dute:

- *Zerbitzariak*: txandaka probatzen dira, komaz bereizita, *Konektatu...* leihoak hartzen dituen bezala idatzita.
- *Ezizena* eta *Ordezko ezizenak*: hartzen den ezizena, eta hura hartuta dagoenean probatzen direnak (gero ezizena
  `_` gehituta). Hutsik utzita, ezizena *Ezizena* ezarpenekoa da.
- *Erabiltzaile-izena*, *Benetako izena*: `WHOIS` komandoak erakusten duena.
- *SASL*: sarearen zerbitzuetan saioa hastea inon sartu aurretik -- *PLAIN*, *Kontua* (bestela ezizena) eta haren
  pasahitzarekin, edo *EXTERNAL*, bezeroaren *Ziurtagiria* erabilita (PEM fitxategi bat bere gakoarekin, TLSk ere
  aurkezten duena).
- *Zerbitzariaren*, *SASL* eta *NickServ* pasahitzak: mahaigainaren gako-sortan gordetzen dira, inoiz ez
  fitxategian. Gako-sortarik gabe ez da ezer gordetzen, eta SASL eta NickServ pasahitzak sarera konektatzean
  eskatzen dira.
- *Sartu automatikoki*: konektatu ondoren sartzen diren kanalak, komaz bereizita; `#channel key` gakoa duen
  batentzat.
- *Komandoak*: konektatu ondoren idatziak, kanaletan sartu aurretik: `/mode me +x; /msg HostServ ON`, `;` bidez
  bereizita.
- *Identifikatu NickServ-en*: konektatu ondoren `IDENTIFY` bidaltzen zaio NickServ-i, SASL gabeko sare batentzat.
- *Konektatu hastean*: Navigator abiaraztean konektatzen da (*Konektatu hastean* ezarpena aktibatuta dagoela).

Erortzen den konexioa berriro egiten da, aldi bakoitzean luzeagoa den itxaronaldi baten ondoren, eta sartuta zegoen
kanaletan berriro sartzen da. Bi minutuz isilik dagoen zerbitzariari han dagoen galdetzen zaio; beste bi minutuz
isilik jarraituz gero, utzi egiten da eta berriro konektatzen da. Bidaltzen dena zerbitzariaren erritmoan ateratzen
da, beraz itsaste luze bat ez da uholdetzat (flood) hartzen.

*Aukerak > Gorde mahaigaina* aukerak sare bakoitzaren leihoa eta haren fitxak gordetzen ditu: mahaigaina kargatzean
berriro konektatzen da eta kanaletan berriro sartzen da.

## Egunkariak

Fitxa bakoitzaren lerroak osagarriaren datu-karpetako `logs/NETWORK/TAB/YYYY-MM-DD.log` fitxategian idazten dira,
testu soil gisa, lerro bana -- `12:00:05 <ada> morning all` --, eta `F3` teklak erakusten ditu. Fitxa bat berriro
irekitzean, haren azken lerroak egunkarietatik irakurtzen dira, *Egunkariko lerroak* lerro baten gainean. *Fitxa
bakoitzaren egunkaria* aukerak egunkariak desaktibatzen ditu.

## DCC

DCCk fitxategiak, eta txatak, zuzenean bidaltzen ditu bi bezeroren artean, zerbitzaririk gabe.

- Eskainitako fitxategi bati buruz galdetzen da, haren izena eta tamainarekin. Onartuz gero, *Deskargen direktorioa*
  ezarpenera doa -- bestela mahaigainaren deskargen karpetara, bestela osagarriaren datu-karpetako `downloads`
  karpetara --, izen propio batekin izen bereko bat dagoeneko badago; izen horretako fitxategi laburrago bat badago,
  falta dena eskatzen da.
- `/dcc send nick file` komandoak, edo panel baten eskuineko klikaren menuko *Bidali IRC DCC bidez...* sarrerak
  fitxategi batean, fitxategi bat eskaintzen du; `/dcc send nick` bakarrik idatzita zein galdetzen du, panelaren
  kurtsorearen azpiko fitxategia lehenik eskainiz.
- `/dcc chat nick` komandoak, edo eskaini eta onartutako txat batek, `=nick` izeneko fitxa bat irekitzen du, non
  idatzitakoa zuzenean beste aldera doan.
- *Transferentziak* aukerak transferentzia guztiak zerrendatzen ditu: jasoa (`<-`) edo bidalia (`->`), zenbat egin
  den, zein azkar, edo nola amaitu den. `Del` teklak kurtsorearen azpikoa bertan behera uzten du.

Bideratzaile baten atzean, beste bezeroak honetara iritsi behar du: ezarri *DCC atakak* (`5000-5010`) eta birbideratu
ordenagailu honetara, eta *DCC helbidea* kanpotik ikusten den helbidera.

## Ezarpenak

*Aukerak > Ezarpenak > IRC bezeroa* orrian daude *Ezizena* eta *Benetako izena* lehenetsiak, *Irteera-mezua*,
*Nabarmentzeko hitzak* (komaz bereizita), lerro bakoitzaren ordua nola erakusten den (*Orduaren formatua*, `%H:%M`
bezala; hutsik, batere ez), fitxa bakoitzak zenbat lerro gordetzen dituen, eta etengailuak: *Erakutsi mIRC
koloreak*, *Txirrina nabarmentzean*, *Jakinarazi nabarmentzean*, *Fitxa bakoitzaren egunkaria* eta *Konektatu
hastean*; eta DCCren *Deskargen direktorioa*, *DCC atakak* eta *DCC helbidea*.
