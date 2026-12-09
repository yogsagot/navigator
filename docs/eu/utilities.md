# Tresnak

## Prozesu-zerrenda

*Tresnak > Prozesu-zerrenda* aukerak exekutatzen ari diren prozesuak erakusten ditu.

![Prozesu-zerrenda leihoa: zortzi prozesu, haien erabiltzailea, egoera, CPU-partaidetza, memoria eta komandoa](shots/process-list.svg)

| Tekla | Zer egiten duen |
|---|---|
| Idaztea, `F4` | Zerrenda iragazi, komandoak, izenak, erabiltzaileak edo zenbakiak testua duten prozesuetara; `Esc` teklak garbitzen du |
| `Ctrl+T` | Prozesuak gurasoen eta seme-alaben zuhaitz gisa erakutsi |
| `Ctrl+H` | Zure prozesuak soilik erakutsi |
| `Ctrl+P`, `Ctrl+U`, `Ctrl+E`, `Ctrl+L`, `Ctrl+Z`, `Ctrl+N` | Ordenatu zenbakiaren, erabiltzailearen, egoeraren, CPU kargaren, memoriaren, komandoaren arabera |
| `Left`, `Right` | Komando luzeak korritu |
| `F3` | Prozesu baten xehetasunak erakutsi |
| `F7` | Aukeratzen duzun seinale bat bidali |
| `F8`, `Del` | Prozesua amaitu, galdetu ondoren |
| `Ctrl+R` | Zerrenda berriro irakurri |

Zutabe baten izenburuan klik eginez, haren arabera ordenatzen da. Seinale bat baimenik ezagatik baztertzen denean, root gisa bidaltzea eskaintzen zaizu.

## Zerbitzuak

*Tresnak > Zerbitzuak* aukerak sistemaren zerbitzuak zerrendatzen ditu eta kontrolatzen ditu, systemd, OpenRC, runit edo SysVinit bidez.

![Zerbitzuak leihoa: zazpi unitate, haien egoera eta abioan hasten diren ala ez](shots/services.svg)

| Tekla | Zer egiten duen |
|---|---|
| `Enter` | Zerbitzu baten xehetasunak erakutsi |
| `F3` | Bere erregistroa erakutsi, eta jarraitu |
| `F4` | Bere konfigurazioa editatu |
| `F5`, `F6`, `F7` | Hasi, berrabiarazi, birkargatu |
| `F8`, `Del` | Gelditu, galdetu ondoren |
| `Ctrl+E`, `Ctrl+D` | Abioan hastea gaitu eta desgaitu |
| `Ctrl+U` | Zure zerbitzuak erakutsi |
| `Ctrl+A` | Mota guztietako unitateak erakutsi |
| `Ctrl+S` | Zerrenda iragazi |
| `Ctrl+R` | Zerrenda berriro irakurri |

Sistemako zerbitzu bat aldatzeak normalean root behar du, eta hori eskaintzen zaizu.

## Sistema-monitorea

*Tresnak > Sistema-monitorea* aukerak prozesadore bakoitzaren karga, erabilitako memoria eta swap-a, eta makinak jakinarazten dituen tenperaturak eta haizagailuen abiadurak erakusten ditu.

![Sistema-monitorea leihoa: prozesadore bakoitzeko barra bat, memoria eta swap-a, eta bi tenperatura](shots/system-monitor.svg)

## Ingurunea editatu

*Tresnak > Editatu ingurunea* aukerak Navigator-etik abiarazitako programei ematen zaizkien ingurune-aldagaiak erakusten ditu, eta aldatzeko aukera ematen du.

![Ingurune-aldagaien editorea: aldagaiak zerrenda batean eta kurtsorearen azpikoaren balioa](shots/environment.svg)

- *Aldagaiak* aukerak izenak zerrendatzen ditu. Kurtsorearen azpikoaren balioa *Balioa* lerroan dago, non editatu dezakezun.
- *Izendatu* aukerak aldagaiari beste izen bat ematen dio.
- *Gehitu* aukerak aldagai berri bat gehitzen du.
- *Ezabatu* aukerak kurtsorearen azpiko aldagaia kentzen du.
- *OK* aukerak aldaketak gordetzen ditu; *Utzi* aukerak guztiak baztertzen ditu.

Aldaketak orduz geroztik Navigator-ek abiarazten dituen programetara iristen dira: kanpoko ikustailea eta editorea, erabiltzaile-menuko komandoak eta kontsolako shell-a. Navigator utzi arte irauten dute.

## Sistema-informazioa

*Tresnak > Sistema-informazioa* aukerak makina zer den erakusten du: *Plaka nagusia* eta prozesadorea, *Disko-unitateak*, *Memoria*, eta *Beste batzuk* atalean sistema, bere kernela, ostalariaren izena eta zenbat denbora daraman piztuta.

![Sistema-informazioa koadroa: plaka nagusia, diskoak, memoria eta sistema](shots/system-information.svg)

## Egutegia

*Tresnak > Egutegia* aukerak hilabete bat erakusten du, gaur markatuta. Asteen azpian, kurtsorearen azpiko eguna idatzita dago [Herrialdea](settings.md#herrialdea) ezarpenen data-formatuan.

![Egutegia leihoa, 2026ko urtarrila erakusten](shots/calendar.svg)

| Tekla | Zer egiten duen |
|---|---|
| Geziak | Egunez egun mugitu |
| `PgUp`, `PgDn` | Aurreko eta hurrengo hilabetea |
| `Ctrl+PgUp`, `Ctrl+PgDn` | Aurreko eta hurrengo urtea |
| `M`, `Y` | Hilabete bat, edo urte bat, zerrenda batetik aukeratu |
| `T` | Gaurkora joan; baita *Joan gaurko datara* botoiak ere |
| `C` | Beste egutegiaren eta egutegi gregoriarraren artean aldatu |
| `Esc` | Egutegia itxi |

*Egutegia* menuak komando berak ditu eta bi gehiago. *Egutegi-mota* aukerak hilabetea beste egutegi batean erakusten du, adibidez hebrearrean, islamiarrean edo persiarrean. *Egutegi-ikuspegia* aukerak hilabete gregoriarraren ondoan haren zer erakusten den adierazten du: bere hilabetea soilik, hilabete gregoriarraren azpian egun hori haren egutegian idatzita, bere hilabetea egun gregoriarra azpian idatzita duela, edo bi hilabeteak aldamenean.

## Karaktere-taula

`Ctrl+B` teklak, edo *Tresnak > Karaktere-taula* aukerak, karaktere bat bilatzen du eta kurtsorea dagoen lekuan idazten du.

![Karaktere-taula koadroa: ezkerrean blokeak, Basic Latin-eko karaktereak, eta aukeratutakoaren izena eta kodeak](shots/character-table.svg)

- *Bilatu* aukerak karaktereak izenaren arabera bilatzen ditu, adibidez `arrow` edo `euro`.
- Ezkerreko zerrendak karaktere-talde bat aukeratzen du, eta haren azpiko lerroak taldeak izenaren arabera mugatzen ditu.
- Eskuineko saretak taldea erakusten du. Kurtsorearen azpiko karakterea behean azaltzen da.
- *Txertatu* aukerak karakterea idazten du, eta *Kopiatu* aukerak arbelean jartzen du.

ASCII karaktere hutsetara ezarritako terminal batean, taula DOS Navigator-en *ASCII taula* da: 256 karaktere, kurtsorearen azpikoaren kodea hamartarrean eta hex-ean erakutsita.

## SmartPad

`Alt+Q` teklak, edo `≡` menuko *SmartPad* aukerak, saio batetik bestera gordetzen den bloc-notes bat irekitzen du. Irekitzen den bakoitzean, amaieran data eta orduarekin lerro bat gehitzen du eta kurtsorea haren azpian jartzen du, beraz bloc-notesa egunkari gisa irakurtzen da. [Editore](editor.md) leiho bat da, eta ixten duzunean bere kabuz gordetzen da.

## Sistema-menua

Menu-barraren ezkerreko muturreko `≡` menuak Navigator osoari dagokiona du.

| Sarrera | Zer egiten duen |
|---|---|
| *Honi buruz* | Bertsioa, lizentzia eta egilea erakusten ditu |
| *Komando-paleta* | Edozein [komando](windows.md#komando-paleta) aurkitzen du bere letra batzuen bidez |
| *Freskatu pantaila* | Pantaila osoa berriro margotzen du, beste programa batek utzi duenaren gainean |
| *Pantailaren atsedena* | Pantaila-babeslea orain abiarazten du |
| *Pantaila-hartzailea*, `Shift+Alt+Ins` | Pantailaren laukizuzen bat arbelera kopiatzen du |
| *Erabiltzaile-pantaila*, `Alt+F5` | [Kontsola](console.md#kontsola) erakusten du tekla bat sakatu arte |
| *Irteera-leihoa*, `Ctrl+O` | Leihoak alde batera uzten ditu kontsolan idazteko, eta itzultzen ditu |
| *SmartPad*, `Alt+Q` | [Bloc-notesa](#smartpad) irekitzen du |
| *Zakarrontzia bai/ez* | Fitxategiak ezabatzeko jaurtitzen diren zakarrontzia erakusten edo ezkutatzen du |
| *Jokoak > Tetris eta Pentix*, `Alt+F9` | [Jokoa](game.md) irekitzen du |

`Alt+X` teklak Navigator uzten du. Aurretik galdetzen du; galderako *Ez galdetu berriro* aukerak, edo [Berrespenak](settings.md#berrespenak) orriko *Irteteko berrespena* aukerak, galdera desaktibatzen du.
