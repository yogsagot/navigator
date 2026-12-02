# Redaktors

`F4` atver redaktorā failu zem kursora. Katra komanda ir arī izvēlnē *Redaktors*, kas atrodas izvēlņu joslā, kamēr
redaktors ir atvērts.

![Redaktors ar Python failu: teksts iekrāsots, un apakšējā rāmī rinda, kolonna, rindas beigas un kodējums](shots/editor.svg)

## Taustiņi

| Taustiņš | Ko tas dara |
|---|---|
| `F2` | Saglabā |
| `Shift+F2` | Saglabā ar citu nosaukumu |
| `Ctrl+F4` | Aizver redaktoru; ja teksts mainīts, vispirms pajautā |
| `Alt+Backspace` | Atsauc |
| `Alt+Shift+Backspace` | Atkārto atsaukto |
| `Ctrl+Y` | Izdzēš rindu |
| `Ctrl+Backspace` | Izdzēš vārdu pa kreisi |
| `Ctrl+N` | Ievieto rindu |
| `F7`, `Ctrl+F7` | [Meklēšana un aizstāšana](#meklēšana-un-aizstāšana) |
| `Alt+G` | [Pāriet uz rindu](#pāriešana-uz-rindu) |
| `Alt+PgUp` | Parāda iepriekš rediģētos failus |

## Faila atvēršana

| Taustiņš vai ieraksts | Ko tas atver |
|---|---|
| `F4` | Failu zem kursora |
| `Alt+F4`, `Ctrl+K`, *Fails > Rediģēt > Alternatīvi rediģēt* | Failu zem kursora otrā redaktorā: skatiet zemāk |
| `Shift+F4`, *Fails > Rediģēt > Rediģēt jaunu failu* | Failu, ko nosaucat [faila lodziņā](dialogs.md#faila-izvēle). Vēl neesošs nosaukums tiek izveidots, kad saglabājat |
| *Fails > Rediģēt > Atvērt...* | Failu, ko izvēlaties faila lodziņā, bez failu pārvaldnieka. Vēl neesošs nosaukums tiek izveidots, kad saglabājat |
| `Alt+PgUp` | Failu no iepriekš rediģēto failu saraksta |

`F4` izmanto Navigator redaktoru, bet *Alternatīvi rediģēt* — citu programmu: to, ko failam norāda `editors.ini`
([failu asociācijas](user-menu.md#failu-asociācijas)), citādi terminālī instalēto redaktoru sarakstu, piemēram,
`vim` vai `nano`, un izvēlētais darbojas pats savā logā. Ja iestatījumu lappusē [Sistēma](settings.md#sistēma)
noņemta atzīme *Iekšējais redaktors*, abi taustiņi samainās vietām: `F4` palaiž `editors.ini` programmu, citādi
`$EDITOR`, bet *Alternatīvi rediģēt* izmanto Navigator redaktoru. `Ctrl+K` ir tāpēc, ka daudzi logu pārvaldnieki
ar `Alt+F4` aizver termināli.

`F4` uz direktorijas atver tās [failu atribūtus](file-operations.md#faila-atribūti).

Iepriekš rediģēts fails atveras vietā, kur to atstājāt.

## Bloki un starpliktuve

Turiet `Shift`, pārvietojot kursoru, vai velciet ar peli, lai iezīmētu bloku.

| Taustiņš | Ko tas dara |
|---|---|
| `Ctrl+Ins`, `Ctrl+C` | Kopē bloku |
| `Shift+Del`, `Ctrl+X` | Izgriež bloku |
| `Shift+Ins`, `Ctrl+V` | Ielīmē |
| `Ctrl+Del` | Izdzēš bloku |
| `Alt+Shift+I`, `Alt+Shift+O` | Palielina un samazina bloka atkāpi |
| `Alt+Shift+U`, `Alt+Shift+L` | Pārveido bloku lielajos, mazajos burtos |
| `Alt+T` | Sakārto bloka rindas |
| `Alt+H` | Paslēpj vai parāda bloku |

[Kopēšana un ielīmēšana](clipboard.md) paskaidro, kuri kopēšanas un ielīmēšanas taustiņi darbojas kurā terminālī.

Apakšizvēlne *Iestatījumi* pārslēdz šī loga uzvedību, piemēram, automātisko atkāpi, rindu numurus un sintakses
izcelšanu. Ar ko sāk jauns redaktors, iestata iestatījumu lappusē [Redaktors/Skatītājs](settings.md#redaktorsskatītājs).

## Meklēšana un aizstāšana

`F7` meklē tekstu un `Ctrl+F7` to aizstāj. `Shift+F7` atkārto pēdējo meklēšanu, ieskaitot aizstāšanu.

Lodziņš atveras ar minējumu par to, ko meklējat: iezīmēto tekstu, ja tas ir vienā rindā, citādi vārdu zem kursora.

![Redaktora aizstāšanas lodziņš: meklējamais teksts, jaunais teksts, opcijas, virziens, apgabals un sākums](shots/editor-replace.svg)

- *Meklēt* ir meklējamais teksts. `Down` šajā rindā atver iepriekšējo meklējumu vēsturi.
- *Jaunais*, aizstājot, ir tas, ko likt tā vietā.

### Opcijas

- *Reģistrjutīgs* atšķir lielos burtus no mazajiem.
- *Tikai veseli vārdi* izlaiž atbilsmi, kas ir daļa no garāka vārda.
- *Pajautāt aizstājot* jautā pirms katras aizstāšanas: *Jā*, *Nē*, *Visus* šai un katrai nākamajai, vai *Atcelt*.

### Kur meklēt

- *Virziens*: *Uz priekšu* uz teksta beigām vai *Atpakaļ* uz tā sākumu.
- *Apgabals*: *Globāli* meklē visā tekstā, *Atlasītais bloks* — tikai iezīmētajā blokā.
- *Sākums*: *No sākuma* sāk apgabala sākumā, *No kursora* — pie kursora.

### Aizstāšana

*OK* aizstāj pirmo atbilsmi. *Aizstāt visus* aizstāj katru un pasaka, cik aizstāts. Katru aizstāšanu var atsaukt
atsevišķi.

### Meklēšanas josla

`Ctrl+F` un `Ctrl+R` lodziņa vietā atver joslu redaktora logā. Tā meklē, kamēr rakstāt, izgaismo katru atbilsmi
ekrānā un var meklēt pēc regulāras izteiksmes.

## Pāriešana uz rindu

![Lodziņš Pāriet uz rindu ar tajā pēdējo ierakstīto numuru 120](shots/go-to-line.svg)

`Alt+G` pajautā rindas numuru un novieto kursoru šajā rindā. Rindas skaita no 1. Lodziņš atveras ar pēdējo
ierakstīto numuru.

## Malas

![Lodziņš Formatēšanas malas: kreisā mala 0, labā mala 72 un rindkopas atkāpe 4](shots/margins.svg)

*Redaktors > Rindkopa > Malas* iestata trīs skaitļus, starp kuriem darbojas rindkopu formatēšana. Tie attiecas tikai
uz šo redaktora logu; sākotnējās vērtības nāk no redaktora iestatījumiem.

- *Kreisā mala* ir kolonna, kurā sākas katra rinda.
- *Labā mala* ir pēdējā kolonna, līdz kurai rinda drīkst sniegties.
- *Rindkopa* ir kolonna, kurā sākas rindkopas pirmā rinda.

Lai formatētu rindkopu, iezīmējiet to kā bloku un nospiediet `Alt+J`, lai to izlīdzinātu abās malās, `Alt+L`, lai
to novietotu pie kreisās malas, `Alt+R` — pie labās, vai `Alt+C`, lai to centrētu. Viss bloks tiek uzskatīts par
vienu rindkopu.

## Sintakses izcelšana

Redaktors un skatītājs iekrāso programmas, tīmekļa lapas, konfigurācijas faila un daudzu citu tekstu atkarībā no
tā, kas ir katra daļa. To, kādu iekrāsojumu fails saņem, nosaka tā nosaukums failā `highlight.ini`, bet skriptam
bez zināmas galotnes — tā pirmā rinda, piemēram, `#!/bin/sh`: *Iestatījumi > Izcelšanas fails* atver šo failu
redaktorā.

```ini
[*.conf]
lexer = ini

[*.txt]
lexer = none
autowrap = on
right_margin = 72
```

- Katra sadaļa ir [failu maska](panels.md#failu-maskas). Valodu izvēlas pirmā sadaļa, kas atbilst failam un nosauc
  `lexer`; failu, ko neviena sadaļa nepaņem, atstāj Pygments uzminēšanai.
- `lexer` nosauc valodu tā, kā to sauc Pygments (`python3 -m pygments -L lexers` tās uzskaita). `none` neiekrāso
  neko; `auto` ļauj Pygments uzminēt pēc nosaukuma un satura.
- Sadaļa var arī iestatīt redaktora opcijas šiem failiem ar nosaukumiem, kādi tiem ir `navigator.ini` sadaļā
  `[editor]`: `auto_indent`, `insert_tabs`, `line_numbers`, `soft_wrap`, `autowrap`, `right_margin`, `line_ending`
  un citas. Katra nāk no pirmās atbilstošās sadaļas, kas to iestata. Paša faila komentāros tās visas uzskaitītas.
  Iepriekš rediģēts fails saglabā opcijas, ar kurām tas tika atstāts.

Vienam logam *Redaktors > Faila tips* (`Ctrl+Shift+H`) izvēlas citu valodu, un *Redaktors > Iestatījumi > Sintakses
izcelšana* izslēdz un ieslēdz iekrāsošanu. Krāsas ir tēmas krāsas.

## Dalītais priekšskatījums

*Editor > Options > Split preview* (`Ctrl+Shift+P`, `‖`) parāda Markdown vai HTML failu atveidotu pa labi no tā teksta, kā to
rāda `F3` [marķējuma skats](viewer.md#ko-tas-rāda-īpaši), un atjauno to, kamēr rakstāt. Atveidotā puse seko tekstam: tās augšā ir daļa,
kurā ir teksta pirmā redzamā rinda. Velciet līniju starp abām pusēm, lai kādu padarītu platāku; dubultklikšķis tās
atkal sadala vienādi. Citiem failiem ieraksts ir pelēks. Fails atkal atveras ar dalījumu tādu, kādu to atstājāt.

![Redaktors ar Markdown failu: teksts kreisajā pusē, tās pašas piezīmes atveidotas labajā](shots/editor-preview.svg)

## Valodu serveri

Valodas serveris ir programma, kas saprot vienu valodu -- Python, C, Rust, Go, TypeScript un citas -- un pasaka, kas
tekstā ir nepareizi, kamēr to raksta. Kad *Editor > Options > Language server* ir ieslēgts, redaktors atver tekstu
serverī, kas paredzēts tā faila veidam, sūta tam to, ko rakstāt, un pasvītro to, ko serveris ziņo. Kad ieslēgti arī
*Line numbers*, atzīme blakus numuram parāda, kas rindā ir: kļūda, brīdinājums vai piezīme.

Serveris zina arī tekstā esošos nosaukumus: kur katrs ir definēts, kur tas lietots un kas tas ir.

| Taustiņš | Ko tas dara |
|---|---|
| `Alt+Down` | Pāriet uz nākamo problēmu, no beigām atkal uz pirmo; tās ziņojums uz brīdi parādās |
| `Alt+Up` | Pāriet uz iepriekšējo |
| `F12` | Pāriet uz vietu, kur definēts nosaukums pie kursora, atverot tā failu, ja tas ir cits -- projektā projekta loga cilnē; vairākas vietas piedāvā lodziņā |
| `Shift+F12` | Katra vieta, kur lietots nosaukums pie kursora, lodziņā; izvēlieties vienu, lai pārietu uz to |
| `Ctrl+Alt+Left` | Atpakaļ uz vietu, no kuras pēdējo reizi pārgāja ar `F12` vai uz atsauci; vēlreiz -- uz iepriekšējo |
| `Ctrl+Shift+I` | Ko serveris saka par nosaukumu pie kursora -- tā tips, dokumentācija -- blakus tam, līdz nākamajam taustiņam |
| `Ctrl+Space` | Nosaukumi, kas var stāvēt pie kursora, lodziņā zem tā; rakstīšana sašaurina sarakstu, `Enter` ieliek izvēlēto iesāktā nosaukuma vietā. Vienīgo ieliek uzreiz |
| `Ctrl+Shift+Space` | Izsaukums, kurā atrodas kursors: tā parametri, rakstāmais izcelts |
| `Ctrl+Alt+L` | Izkārto tekstu tā, kā to dara serveris: atkāpes, tukšumi, rindu pārnesumi. Ja iezīmēts bloks, tikai tā rindas, ja serveris to prot |
| `Shift+F6` | Pārdēvē nosaukumu pie kursora: pajautā jauno nosaukumu un tad nomaina to visur, kur tas lietots |
| `Alt+Enter` | Ko serveris piedāvā šeit izdarīt -- novērst problēmu zem kursora, sakārtot importus -- lodziņā; izvēlieties vienu, lai to izdarītu |

Tas, ko tie maina, tiek mainīts redaktorā, nekad uzreiz diskā: fails, kuru izmaiņa skar, bet kas nav atvērts, tiek
atvērts savā logā, teksts izmainīts un atstāts nesaglabāts, lai to varētu apskatīt un saglabāt -- vai tur atsaukt,
pa vienam solim katram failam. Papildinājums, kam vajadzīgs imports, atnes arī to, tajā pašā atsaukšanas solī.

Daļa no tā notiek pati, kamēr rakstāt: pēc `.` atveras nosaukumu lodziņš, bet pēc `(` izsaukuma parametri parādās
blakus kursoram un, rakstot komatus, seko no viena uz nākamo -- kuras rakstzīmes to dara, izvēlas serveris.

Tie visi ir *Editor > Language server* un, tekstā noklikšķinot ar labo pogu, *Language server tools*, kopā ar *Problems...* (`Ctrl+Alt+P`), kas parāda visas problēmas lodziņā, lai
izvēlētos vienu. Arī peles turēšana virs pasvītrota vārda parāda tā ziņojumu. `Ctrl+Shift+I` un `Ctrl+Shift+Space`
Navigator sasniedz tikai terminālī, kas runā kitty tastatūras protokolu; citur izmantojiet izvēlni.

Jaunam redaktoram šī opcija ir izslēgta; *Valodas serveris* sadaļā *Options > Configuration > Editor/Viewer* to ieslēdz
visiem. Kurš serveris darbojas kuram failam, nosaka `lsp.ini` blakus `navigator.ini`, ko atver *Options > Language
servers file edit*:

```ini
[*.py;*.pyi]
command = pylsp
language = python
roots = pyproject.toml;setup.py;.git
```

- Katra sadaļa ir [failu maska](panels.md#failu-maskas); serveri izvēlas pirmā sadaļa, kas atbilst failam.
- `command` ir servera komandrinda. Tukša vai `none` nozīmē, ka šiem failiem servera nav.
- `language` ir valodas nosaukums tā, kā to zina serveri.
- `roots` nosauc failus vai mapes, kas iezīmē projekta augšējo mapi; tos meklē, sākot no faila mapes uz augšu.
  Serveri palaiž vienreiz katram projektam, un to kopīgi izmanto visi projekta faili; to aptur minūti pēc tam, kad
  aizvērts tā pēdējais fails.

Failā uzskaitīti parastie serveri: `pylsp`, `clangd`, `rust-analyzer`, `gopls`, `typescript-language-server`,
`bash-language-server`, `lua-language-server` un `jdtls`. Tie nav Navigator daļa: instalējiet tos, kurus vēlaties.
Par neinstalētu serveri pasaka vienreiz, kad kāds fails to pirmo reizi pieprasa. Serverī atver tikai failus diskā;
failu attālā diskā vai arhīvā rediģē tāpat kā līdz šim.

## Projekti

![Projekts: tā mapes koks kreisajā pusē, divi faili cilnēs un otrā faila teksts](shots/project.svg)

*File > Projects > Open...* izvēlas mapi no [koka](trees.md#direktorijas-maiņa) un atver to kā projektu: redaktora logu
ar mapes failiem kokā kreisajā pusē un cilni katram atvērtajam failam virs teksta. Mape var būt uz diska vai jebkur,
kur sniedzas panelis, piemēram, SFTP serverī, arhīvā vai konteinerā; fails no cita diska tiek ielādēts un saglabājot
nosūtīts atpakaļ, kā to dara `F4`.

| Taustiņš vai pele | Ko tas dara |
|---|---|
| `Enter` vai dubultklikšķis uz faila kokā | Atver to cilnē vai parāda tā cilni |
| `Enter` uz direktorijas, `+`, `-` | Atver vai aizver zaru |
| `Alt+F1` | Pārvietojas starp koku un tekstu |
| `Ctrl+Tab`, `Ctrl+Shift+Tab` | Nākamā cilne, iepriekšējā |
| Klikšķis uz cilnes | Parāda tās failu |
| Klikšķis uz cilnes `×` | Aizver to; ja teksts mainīts, vispirms jautā |
| Cilnes vilkšana | Pārvieto to joslā |
| Labais klikšķis uz cilnes | *Close*, *Close all*, *Close all but this* |
| Līnijas starp koku un tekstu vilkšana | Padara koku platāku vai šaurāku; dubultklikšķis atjauno platumu |
| `Ctrl+R`, `Ctrl+H` kokā | Nolasa koku vēlreiz; rāda vai slēpj punktfailus |

Katra cilne patur savu kursoru, bloku, marķierus un atsaukšanu, un `F2`, meklēšana un izvēlne *Editor* darbojas ar
redzamo cilni. `Ctrl+F2` saglabā visas mainītās cilnes. Aizverot logu, tas pēc kārtas jautā par katru mainīto failu.

*File > Projects > List...* uzskaita iepriekš atvērtos projektus, jaunākos vispirms, kā rediģēto failu saraksts
(`Space` piesprauž, `Delete` aizmirst). Projekts atveras tāds, kādu to atstājāt: tā cilnes, redzamā cilne, katra faila
vieta, koka platums un atvērtie zari. Pēdējie pieci atvērtie projekti ir arī pašas izvēlnes *Projects* beigās, numurēti no `1` līdz `5`.
