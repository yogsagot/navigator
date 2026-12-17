# Git

Git spraudnis ienes Navigator git: katra faila statusu un zaru paneļos, un PyCharm git rīkus -- repozitorija
vēsturi ar tā zariem, logu izmaiņu pievienošanai un iesūtīšanai un zaru lodziņu. Tas strādā ar repozitoriju, kurā
atrodas aktīvais panelis, un pats palaiž komandu `git`, tāpēc tam vajag tikai instalētu git.

| Komanda | Taustiņš | Ko tā atver |
|---|---|---|
| `Rīki > Spraudņi > Git > Vēsture` | `Ctrl+Shift+G` | [Vēsture](#vēsture) |
| `Rīki > Spraudņi > Git > Iesūtīt...` | `Alt+Shift+G` | [Iesūtīšanas logs](#iesūtīšanas-logs) |
| `Rīki > Spraudņi > Git > Zari...` | `Ctrl+Shift+B` | [Zari](#zari) |

Taustiņš, ko jau izmanto cits spraudnis vai jūsu taustiņu piesaistes, paliek brīvs; `Iestatījumi > Konfigurācija >
Taustiņu piesaiste` logu taustiņus rāda sadaļās *Git vēsture* un *Git iesūtīšana*. Ārpus repozitorija komandas ir
pelēkas, un izvēlne pasaka, kāpēc. Paneļa faila konteksta izvēlnē (zem *Spraudņi*) ir *Git: faila vēsture*, kas
atver tikai šī faila vēsturi.

## Vēsture

Kreisajā pusē ir zari: *Visi zari*, pašreizējais (*HEAD*), lokālie, attālie (pēc attālā repozitorija) un birkas.
`Enter` uz zara parāda tā vēsturi.

Labajā pusē ir iesūtījumi, jaunākie augšā, katram iesūtījumu grafs, zari un birkas pie tā, temats, autors, datums un
īsais kods. Rakstītais nonāk *Filtrs* rindā virs tiem, kas atstāj tikai tos iesūtījumus, kuru tematā, autorā vai kodā
ir katrs ierakstītais vārds. Vēsture nolasa tik iesūtījumu, cik norādīts `Iestatījumi > Uzstādījumi > Git` (sākumā
1000).

Zem iesūtījumiem ir tas, kas zem kursora (kods, autors, datums un viss ziņojums), un faili, ko tas mainīja. `Enter` vai
`F3` uz faila parāda to blakus tā versijai pirms iesūtījuma.

| Taustiņš | Ko tas dara |
|---|---|
| `Tab`, `Shift+Tab` | Pārvietoties starp zariem, iesūtījumiem un failiem |
| `Enter` | Uz zara: parādīt tā vēsturi; uz iesūtījuma: pāriet pie tā failiem; uz faila: parādīt tā izmaiņas |
| `F3` | Fails zem kursora blakus tā versijai pirms iesūtījuma |
| `Ctrl+A` | Visu zaru vēsture |
| `Ctrl+R` | Nolasīt repozitoriju vēlreiz |
| `Esc` | Aizvērt logu |

## Iesūtīšanas logs

Darba koka izmaiņas grupās *Konflikti*, *Pievienotie*, *Izmaiņas* un *Neizsekotie*, katram failam tas burts, ko tam
dod paneļi: `M` mainīts, `A` pievienots, `D` dzēsts, `R` pārdēvēts, `?` neizsekots, `U` konfliktā. Fails, kas mainīts
gan pievienotajā, gan pēc tam, parādās divreiz.

| Taustiņš | Ko tas dara |
|---|---|
| `Space`, `Ins` | Pievienot failu zem kursora vai izņemt, ja tas jau pievienots; uz grupas virsraksta: visu grupu. Konfliktā esoša faila pievienošana atzīmē to kā atrisinātu |
| `Gray +`, `Gray -` | Pievienot visas izmaiņas, izņemt visu pievienoto |
| `Enter`, `F3` | Fails blakus otrai tā versijai: pievienots fails blakus HEAD versijai, pārējie blakus pievienotajai |
| `F4` | Labot failu |
| `Ctrl+Enter` | Iesūtīt |
| `Ctrl+R` | Nolasīt darba koku vēlreiz |

Ziņojumu rakstiet rindā *Ziņojums* vai visu Navigator redaktorā ar *Ziņojums...*: saglabājiet to tur, un logs to
paņem atpakaļ. Atzīmējiet *Labot pēdējo*, lai mainītu pēdējo iesūtījumu, nevis veidotu jaunu; tukšs ziņojums tad
tiek aizpildīts ar pēdējā iesūtījuma ziņojumu. *Iesūtīt* ir pelēks, līdz kaut kas ir pievienots un ir ziņojums.
*Atsaukt...* pēc jautājuma atsauc izmaiņas failā zem kursora (vai visā grupā, uz tās virsraksta); faili, kurus git
neizseko, paliek neskarti.

Logs nolasa darba koku vēlreiz ikreiz, kad Navigator saglabā failu vai pabeidz kopēšanu, pārvietošanu vai dzēšanu.

Citi spraudņi loga *Git* izvēlnei var pievienot citus ziņojuma rakstīšanas veidus: asistenta spraudņa *Ieteikt
ziņojumu (Asistents)...* to uzraksta no pievienotā.

## Zari

Zaru lodziņš: tā virsraksts ir pašreizējais zars, tad *Jauns zars...*, *Pārslēgties uz birku vai versiju...*, lokālie
zari un attālie. Izvēloties zaru, atveras tas, ko ar to var darīt:

- *Pārslēgties* pārslēdzas uz to. Attāls zars tiek izveidots kā jauns lokāls zars, kas seko tam.
- *Jauns zars no šī...* izveido zaru, kas sākas tur, un pārslēdzas uz to.
- *Apvienot ar pašreizējo* apvieno to ar pašreizējo zaru. Ja apvienošana apstājas pie konfliktiem, lodziņš to pasaka:
  atrisiniet tos, pievienojiet failus iesūtīšanas logā un iesūtiet.
- *Pārdēvēt...* pārdēvē lokālu zaru.
- *Dzēst* pēc jautājuma dzēš lokālu zaru. Zaru, kura iesūtījumi nav nevienā citā zarā, dzēš tikai pēc otra jautājuma.

Ja git atsakās (piemēram, darba kokā ir izmaiņas, ko pārslēgšanās pārrakstītu), tiek parādīts tā paša ziņojums. Pēc
katras izmaiņas paneļi un atvērtie spraudņa logi nolasa repozitoriju vēlreiz.

## Statuss paneļos

Git darba kokā katrs fails un direktorija, ko panelis rāda, beidzas ar burtu `Iestatījumi > Krāsas` *VCS* ierakstu
krāsās:

| Burts | Nozīme |
|---|---|
| `M` | Mainīts |
| `A` | Pievienots (sagatavots iesūtīšanai) |
| `D` | Dzēsts |
| `R` | Pārdēvēts vai kopēts |
| `?` | Neizsekots |
| `!` | Ignorēts |
| `U` | Nesapludināts: konflikts, kas jāatrisina |

Direktorija saņem stiprāko burtu no tā, kas tajā mainīts (`U`, tad `M`, `D`, `R`, `A`, `?`); ignorēts fails par savu
direktoriju neko nesaka. Paneļa virsraksts nosauc zaru un cik tas apsteidz augšupējo zaru vai atpaliek no tā
(`main ↑2↓1`; atvienots HEAD rāda savu iesūtījumu), un virsraksta paskaidrojums saka to pašu vārdos. Zars atkāpjas,
pirms ceļš tiktu saīsināts tik ļoti, ka to vairs nevar izlasīt.

Git tiek nolasīts pēc katra saraksta, spraudņa paša pavedienā, tāpēc lēns `git status` paneli nekad neaiztur. Ar
ieslēgtu *Automātiski atjaunot paneļus* (`Iestatījumi > Failu pārvaldnieks > Iestatīšana`) ārpus Navigator izdarīts `git add`
vai `git commit` ir redzams uzreiz. Tiek lasīts tikai lokālais disks, nekad arhīvs vai *Meklēt:* saraksts.

## Uzstādījumi

`Iestatījumi > Uzstādījumi > Git`:

| Uzstādījums | Ko tas dara |
|---|---|
| *Iesūtījumi vienā nolasīšanā* | Cik iesūtījumu nolasa vēsture |
| *Zīmēt iesūtījumu grafu* | Grafs blakus tematiem |
| *Atvērt vēsturi ar visiem zariem* | Vēsture sākas ar visu zaru vēsturi, citādi ar pašreizējo zaru |
| *Git marķējums* | Katra faila burts un zars paneļos ([Statuss paneļos](#statuss-paneļos)) |
