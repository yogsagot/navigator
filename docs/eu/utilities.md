# Tresnak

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
| *Jokoa*, `Alt+F9` | [Jokoa](game.md) irekitzen du |

`Alt+X` teklak Navigator uzten du. Aurretik galdetzen du; galderako *Ez galdetu berriro* aukerak, edo [Berrespenak](settings.md#berrespenak) orriko *Irteteko berrespena* aukerak, galdera desaktibatzen du.
