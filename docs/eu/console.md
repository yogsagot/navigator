# Komando-lerroa eta kontsola

Panelen azpian komando-lerro bat dago, eta leihoen atzean kontsola bat: zure shell-a exekutatzen den terminal bat.

## Komando-lerroa

Panel batek teklatua duenean idazten duzun guztia komando-lerrora doa. `Enter` teklak shell-ean exekutatzen du, panel aktiboaren karpetan, eta irteera kontsolan agertzen da.

![Komando-lerroa 'cat s' idatzita eta hura osatzen duten bi izenen zerrenda](shots/completion.svg)

| Tekla | Zer egiten duen |
|---|---|
| `Enter` | Komandoa exekutatu |
| `Ctrl+Enter` | Kurtsorearen azpiko fitxategiaren izena lerroan jarri |
| `Ctrl+E`, `Ctrl+X` | Aurreko eta hurrengo komandoa berreskuratu |
| `Tab` | Idazten ari zaren hitza osatu, lerroak testua duenean |
| `Esc` | Lerroa garbitu |

Lerroak testua duen bitartean, `Left`, `Right`, `Home` eta `End` teklek editatzen dute. Panel bateko programa baten gainean `Enter` sakatzean, programa exekutatzen da.

Komando baten ondoren panelek beren karpetak berriro irakurtzen dituzte, eta panel aktiboak shell-a jarraitzen du komandoak karpeta aldatu badu.

## Kontsola

`Ctrl+O` teklak leihoak ezkutatzen ditu eta kontsola erakusten du; `Ctrl+O` berriz sakatzean leihoak itzultzen dira. Leihoak ezkutatuta dauden bitartean, teklak shell-era doaz, edo hartan exekutatzen ari den programara.

![Kontsola: shell-aren prompt-ean idatzitako bi komando, ls -l eta git status --short, haien irteerarekin, eta komando-lerroa behean](shots/console.svg)

`Shift+PgUp` eta `Shift+PgDn` teklek kontsolak erakutsi duenean atzera korritzen dute, eta `Shift+Up` eta `Shift+Down` teklek lerroz lerro.

Kontsolan programa bat exekutatzen ari den bitartean, tekla guztiak hark jasotzen ditu, `F1` eta `F10` barne; irten programatik lehenik bere erara.

## Komandoa leiho batean

Komando bat bere leihoan exekuta daiteke, panelen ondoan, kontsolan egin beharrean. Hasi komando-lerroa `&` karakterearekin, edo sakatu `Shift+Enter` `Enter` teklaren ordez.

![Urruneko shell bat ssh backup@files.example.org izeneko leiho batean: zerbitzariaren agurra eta df komando bat bere irteerarekin](shots/command-window.svg)

Leihoko programak tekla guztiak jasotzen ditu, beste leiho bat aurrera ekartzen dutenak izan ezik. Amaitzean leihoak bere irteera gordetzen du eta izenburuak nola amaitu zen adierazten du; `Esc` edo `Enter` teklek leihoa ixten dute. Programa exekutatzen ari den bitartean leihoa ixteak programa amaitzen du.

*Tresnak > Urruneko shell-a* aukerak zerbitzari baten, edukiontzi baten edo gailu baten shell bat irekitzen du halako leiho batean.

## Komando bat exekutatu

*Fitxategia > Exekutatu SE komandoa* aukerak komando bat eskatzen du, komando-lerroaren historia partekatzen duen lerro batean.

- *Leiho batean* aukerak bere leihoan exekutatzen du, kontsolan ez.
- *Handituta* aukerak leiho hori mahaigain osoaren gainean irekitzen du.
- *Modala* aukerak teklatua leiho horretan mantentzen du itxi arte.

## Komandoen historia

`Alt+F8` teklak, edo *Tresnak > Komandoen historia* aukerak, idatzitako komandoak zerrendatzen ditu, berriena azkenean.

![Komandoen historia koadroa: sei komando, lehena gordetzat markatuta, eta Exekutatu, Kendu, Editatu, Hil eta Utzi botoiak](shots/command-history.svg)

- *Exekutatu* aukerak, edo `Enter` teklak, kurtsorearen azpiko komandoa exekutatzen du.
- *Kendu* aukerak komando-lerroan jartzen du, exekutatu gabe.
- *Editatu* aukerak koadro batean aldatzen du; aldatutako komandoa berriena bihurtzen da.
- *Hil* aukerak, edo `Del` teklak, historiatik kentzen du.

Zerrendan idaztean, testua gainean dagoen *Iragazkia* lerrora doa, eta zerrendak testua duten komandoak soilik erakusten ditu, maiuskulak eta minuskulak bereiztu gabe; `Esc` teklak garbitzen du, eta ondoko *X* aukerak ere bai.

*Tresnak > Historia-bilaketa lausoa*, `Alt+Shift+F8`, aukerak hemen eta shell-ean idatzitako komandoetan bilatzen du `fzf` erabiliz.

## Fitxategi-historiak

`Alt+PgDn` teklak lehenago ikusitako fitxategiak zerrendatzen ditu eta `Alt+PgUp` teklak lehenago editatutakoak; *Tresnak* menuko *Ikuspen-historia* eta *Edizio-historia* dira. *Ireki* aukerak kurtsorearen azpiko fitxategia berriro irekitzen du, eta *Ezabatu sarrera* aukerak zerrendatik kentzen du.
