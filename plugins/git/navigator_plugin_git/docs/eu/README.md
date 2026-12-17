# Git

git osagarriak git dakar Navigator-era: fitxategi bakoitzaren egoera eta adarra paneletan, eta PyCharm-en git
tresnak -- biltegi baten historia bere adarrekin, aldaketak prestatu eta commit egiteko leiho bat, eta adarren
koadroa. Panel aktiboa dagoen biltegiarekin lan egiten du, eta `git` komandoa berak exekutatzen du; beraz, git
instalatuta besterik ez du behar.

| Komandoa | Tekla | Zer irekitzen duen |
|---|---|---|
| `Tresnak > Osagarriak > Git > Egunkaria` | `Ctrl+Shift+G` | [Egunkaria](#egunkaria) |
| `Tresnak > Osagarriak > Git > Commit...` | `Alt+Shift+G` | [Commit leihoa](#commit-leihoa) |
| `Tresnak > Osagarriak > Git > Adarrak...` | `Ctrl+Shift+B` | [Adarrak](#adarrak) |

Beste osagarri batek edo zure laster-teklek dagoeneko erabiltzen duten tekla libre uzten da;
`Aukerak > Konfigurazioa > Laster-teklak` aukerak leihoen teklak *Git egunkaria* eta *Git commit* ataletan
erakusten ditu. Biltegitik kanpo komandoak grisez agertzen dira, eta menuak zergatik den esaten du. Panel bateko
fitxategiaren laster-menuak (eskuineko klikarekin, *Osagarriak* azpian) *Git: fitxategi honen historia* du, fitxategi
horren egunkaria soilik irekitzen duena.

## Egunkaria

Ezkerrean daude adarrak: *Adar guztiak*, aktibo dagoena (*HEAD*), adar lokalak, urrunekoak urruneko biltegiaren
arabera, eta etiketak. `Enter` sakatuta horietako baten gainean, haren historia erakusten da.

Eskuinean daude commit-ak, berriena goian, bakoitza commit-en grafoarekin, bertan dauden adar eta etiketekin, bere
gaiarekin, egilearekin, datarekin eta hash laburrarekin. Idazten dena haien gaineko *Iragazkia* lerrora doa, eta
horrek idatzitako hitz guztiak gaian, egilean edo hash-ean dituzten commit-ak soilik uzten ditu. Egunkariak
`Aukerak > Ezarpenak > Git` aukerak adina commit irakurtzen ditu (hasieran 1000).

Commit-en azpian kurtsorearen azpikoa dago (haren hash-a, egilea, data eta mezu osoa) eta aldatu zituen fitxategiak.
`Enter` edo `F3` fitxategi baten gainean sakatuta, commit-aren aurreko bertsioaren ondoan erakusten da.

| Tekla | Zer egiten duen |
|---|---|
| `Tab`, `Shift+Tab` | Adarren, commit-en eta fitxategien artean mugitu |
| `Enter` | Adar batean, haren historia erakutsi; commit batean, haren fitxategietara joan; fitxategi batean, haren aldaketak erakutsi |
| `F3` | Kurtsorearen azpiko fitxategia commit-aren aurreko bertsioaren ondoan |
| `Ctrl+A` | Adar guztien historia |
| `Ctrl+R` | Biltegia berriro irakurri |
| `Esc` | Leihoa itxi |

## Commit leihoa

Lan-zuhaitzeko aldaketak, *Gatazkak*, *Prestatuta*, *Aldaketak* eta *Jarraitu gabeak* taldeetan, fitxategi bakoitza
panelek ematen dioten letrarekin: `M` aldatua, `A` gehitua, `D` ezabatua, `R` berrizendatua, `?` jarraitu gabea, `U`
gatazkan. Prestatutakoan eta ondoren ere aldatu den fitxategia bi aldiz agertzen da.

| Tekla | Zer egiten duen |
|---|---|
| `Space`, `Ins` | Kurtsorearen azpiko fitxategia prestatu, edo prestatuta badago, kendu; talde baten goiburuan, talde osoa. Gatazkan dagoen fitxategia prestatzean konpondutzat markatzen da |
| `Gray +`, `Gray -` | Aldaketa guztiak prestatu, prestatutako guztia kendu |
| `Enter`, `F3` | Fitxategia bere beste bertsioaren ondoan: prestatutako fitxategia HEAD-ekoaren ondoan, besteak prestatutakoaren ondoan |
| `F4` | Fitxategia editatu |
| `Ctrl+Enter` | Commit egin |
| `Ctrl+R` | Lan-zuhaitza berriro irakurri |

Idatzi mezua *Mezua* lerroan, edo oso-osorik Navigator-en editorean *Mezua...* botoiarekin: gorde bertan, eta leihoak
berriro hartuko du. Markatu *Zuzendu* azken commit-a aldatzeko, berri bat egin beharrean; orduan mezu hutsa azken
commit-aren mezuarekin betetzen da. *Commit* grisez dago zerbait prestatuta egon eta mezua egon arte. *Desegin...*
botoiak, galdetu ondoren, kurtsorearen azpiko fitxategiaren aldaketak desegiten ditu (edo talde osoarenak, haren
goiburuan); git-ek jarraitzen ez dituen fitxategiak ez dira ukitzen.

Leihoak lan-zuhaitza berriro irakurtzen du Navigator-ek fitxategi bat gordetzen duen edo kopiatzea, lekuz aldatzea
edo ezabatzea amaitzen duen bakoitzean.

Beste osagarri batzuek mezua idazteko moduak gehi ditzakete leihoaren *Git* menuan: assistant osagarriaren
*Iradoki mezua (Laguntzailea)...* aukerak prestatutakotik idazten du mezua.

## Adarrak

Adarren koadro bat: haren izenburua aktibo dagoen adarra da, eta ondoren *Adar berria...*, *Aldatu etiketara edo
berrikuspenera...*, adar lokalak eta urrunekoak. Adar bat aukeratzean, harekin egin daitekeena irekitzen da:

- *Aldatu* aukerak harengana aldatzen du. Urruneko adarra hari jarraitzen dion adar lokal berri gisa ateratzen da.
- *Adar berria hemendik...* aukerak handik hasten den adar bat sortu eta harengana aldatzen du.
- *Batu unekoarekin* aukerak aktibo dagoen adarrean batzen du. Batzea gatazketan gelditzen bada, koadro batek hala
  esaten du: konpondu gatazkak, prestatu fitxategiak Commit leihoan eta egin commit.
- *Berrizendatu...* aukerak adar lokal bat berrizendatzen du.
- *Ezabatu* aukerak adar lokal bat ezabatzen du, galdetu ondoren. Commit-ak beste inongo adarretan ez dituen adarra
  bigarren galdera baten ondoren baino ez da ezabatzen.

Git-ek uko egiten duenean (adibidez, lan-zuhaitzean adar-aldaketak gainidatziko lituzkeen aldaketak daudenean),
haren mezua bera erakusten da. Aldaketa bakoitzaren ondoren, panelek eta osagarriaren leiho irekiek biltegia berriro
irakurtzen dute.

## Egoera paneletan

Git lan-zuhaitz batean, panel batek zerrendatzen duen fitxategi eta karpeta bakoitza letra batekin amaitzen da,
`Aukerak > Koloreak` aukerako *VCS* sarreren koloreekin:

| Letra | Esanahia |
|---|---|
| `M` | Aldatua |
| `A` | Gehitua (prestatuta) |
| `D` | Ezabatua |
| `R` | Berrizendatua edo kopiatua |
| `?` | Jarraitu gabea |
| `!` | Ezikusia |
| `U` | Batu gabea: konpondu beharreko gatazka |

Karpeta batek bere azpian aldatutakoaren letrarik indartsuena hartzen du (`U`, gero `M`, `D`, `R`, `A`, `?`);
ezikusitako fitxategi batek ez du ezer esaten bere karpetaz. Panelaren izenburuak adarra izendatzen du, bere
upstream-aren aurretik eta atzetik zenbat dagoen adierazita (`main ↑2↓1`; HEAD askatu batek bere commit-a
erakusten du), eta izenburuaren argibideak gauza bera esaten du hitzez. Adarrak lekua uzten du bidea irakurtzeko
laburregi geratu aurretik.

Git zerrenda bakoitzaren ondoren irakurtzen da, osagarriaren hari propioan; beraz, `git status` motel batek ez du
inoiz panela geldiarazten. *Freskatu panelak automatikoki* aktibatuta dagoenean
(`Aukerak > Fitxategi-kudeatzailea > Konfiguratu`), Navigator-etik kanpo egindako `git add` edo `git commit` bat
berehala ikusten da. Disko lokala soilik irakurtzen da, inoiz ez artxibo bat edo *Bilatu:* zerrenda bat.

## Ezarpenak

`Aukerak > Ezarpenak > Git`:

| Ezarpena | Zer egiten duen |
|---|---|
| *Aldi bakoitzean irakurritako commit-ak* | Egunkariak zenbat commit irakurtzen dituen |
| *Marraztu commit-en grafoa* | Grafoa gaien ondoan |
| *Ireki egunkaria adar guztietan* | Egunkaria adar guztien historiarekin hasten da; bestela, aktibo dagoen adarrarekin |
| *Git egoera* | Fitxategi bakoitzaren letra eta adarra paneletan ([Egoera paneletan](#egoera-paneletan)) |
