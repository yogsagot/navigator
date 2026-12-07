# Redaktors

`F4` attaisa failu zam kursora redaktorā. Kotra komanda ir ari izvieļnī *Redaktors*, kura ir izvieļnis joslā, kamēr ir
attaiseits redaktors.

![Redaktors Python failam: teksts izkruosots, a apakšejā ramī ir rinda, kolona, rindu beigys i kodiejums](shots/editor.svg)

## Taustini

| Tausteņs | Kū tys dora |
|---|---|
| `F2` | Saglobuot |
| `Shift+F2` | Saglobuot zam cyta vuorda |
| `Ctrl+F4` | Aiztaisa redaktoru; ja teksts bejs maineits, pyrma tam vaicoj |
| `Alt+Backspace` | Atsaukt |
| `Alt+Shift+Backspace` | Atkuortuot |
| `Ctrl+Y` | Dzēst rindu |
| `Ctrl+Backspace` | Dzēst vuordu pa kreisi |
| `Ctrl+N` | Īlikt rindu |
| `F7`, `Ctrl+F7` | [Meklēšona i aizstuošona](#meklēšona-i-aizstuošona) |
| `Alt+G` | [Puorīt iz rindu](#puorīt-iz-rindu) |
| `Alt+PgUp` | Saroksts ar agrōk lobuotajim failim |

## Faila attaiseišona

| Tausteņs voi īraksts | Kū tys attaisa |
|---|---|
| `F4` | Failu zam kursora |
| `Alt+F4`, `Ctrl+K`, *Fails > Lobuot > Alternativi lobuot* | Failu zam kursora ūtrā redaktorā: sk. zam |
| `Shift+F4`, *Fails > Lobuot > Lobuot jaunu failu* | Failu, kuru nūsaucit [faila lūgā](dialogs.md#faila-izavieleišona). Vuords, kura vēļ nav, teik izveidots, kod saglobuojat |
| *Fails > Lobuot > Attaiseit...* | Failu, kuru izalaseit faila lūgā, bez faila pōrvaldnīka. Vuords, kura vēļ nav, teik izveidots, kod saglobuojat |
| `Alt+PgUp` | Failu nu saroksta ar agrōk lobuotajim failim |

`F4` lītoj Navigator redaktoru, a *Alternativi lobuot* cytu programu: tū, kuru failam nūsauc `editors.ini`
([failu asociacejis](user-menu.md#failu-asociacejis)), a ja tuos nav, terminalī īstateitū redaktoru sarokstu, pīmāram
`vim` voi `nano`, i izalasātais darbojas sovā lūgā. Ja [Sistemys](settings.md#sistema) īstatejumu lopā nūjimta atzeime
*Īškejais redaktors*, tauste mainojas vītom: `F4` paleidž programu nu `editors.ini`, a ja tuos nav, `$EDITOR`, a
*Alternativi lobuot* lītoj Navigator redaktoru. `Ctrl+K` ir tamdēļ, ka daudzi lūgu pōrvaldnīki aiztaisa terminalu ar
`Alt+F4`.

`F4` iz direktorejis attaisa jōs [faila atributus](file-operations.md#faila-atributi).

Fails, kurs bejs lobuots agrōk, attaisejas tī, kur jū atstuoju.

## Bloki i storpliktuve

Turit `Shift`, puorvītojūt kursoru, voi vylkit ar pelli, kab atzeimuotu bloku.

| Tausteņs | Kū tys dora |
|---|---|
| `Ctrl+Ins`, `Ctrl+C` | Kopēt bloku |
| `Shift+Del`, `Ctrl+X` | Izgrīzt bloku |
| `Shift+Ins`, `Ctrl+V` | Īlimēt |
| `Ctrl+Del` | Dzēst bloku |
| `Alt+Shift+I`, `Alt+Shift+O` | Bloks pa lobi i bloks pa kreisi |
| `Alt+Shift+U`, `Alt+Shift+L` | Bloku īt par lelajom burtim, par moziejom burtim |
| `Alt+T` | Kuortuot bloka rindys |
| `Alt+H` | Slēpt voi ruodeit bloku |

[Kopiešona i īlimšona](clipboard.md) skaidroj, kuri kopiešonys i īlimšonys taustini darbojas kurā terminalī.

Apakšizvieļnis *Īstatejumi* pōrslēdz itō lūga uzvedeibu, pīmāram automatisku īsprīžšonu, rindu numerus i sintaksis
izceļšonu. Ar kū suoksīs jauns redaktors, īstata [Redaktors/Skotuojs](settings.md#redaktorsskotuojs) īstatejumu lopā.

## Meklēšona i aizstuošona

`F7` meklej tekstu, a `Ctrl+F7` aizstoj jū. `Shift+F7` atkuorto pādejū meklēšonu, aizstuošonu īskaitūt.

Lūgs attaiseidzās ar pīņāmumu, kū jyus meklejit: atzeimuotais teksts, ja tys ir vīnā rindā, a cytaiž vuords zam
kursora.

![Redaktora aizstuošonys lūgs: meklējamais teksts, jaunais teksts, īstatejumi, virzīņs, apgabals i suokums](shots/editor-replace.svg)

- *Meklēt* ir teksts, kuru meklēt. `Down` itymā rindā attaisa agrōkū meklēšonu vāsturi.
- *Jauns*, aizstuojūt, ir tys, kū īlikt jō vītā.

### Īstatejumi

- *Reģistrjuteigs* škir lelūs burtus nu moziejim.
- *Viņ vasali vuordi* nūlaiž sakrytumu, kurs ir garuoka vuorda daļa.
- *Pavaicuot aizstuojūt* vaicoj pyrma kotrys aizstuošonys: *Jā*, *Nā*, *Vysus* šytai i vysom tuoluokajom, voi *Atceļt*.

### Kur meklēt

- *Virzīņs*: *Puorsyutejumi* iz teksta beigom voi *Atpakaļ* iz jō suokumu.
- *Apgabals*: *Globali* meklej vysā tekstā, *Atlaseits teksts* viņ atzeimuotajā blokā.
- *Suokums*: *Nu suokuma* suok nu apgabala suokuma, *Nu kursora* nu kursora.

### Aizstuošona

*OK* aizstoj pyrmū sakrytumu. *Aizstuot vysus* aizstoj kotru i pasoka, cik tyka aizstuoti. Kotru aizstuošonu var atsaukt
atseviški.

### Meklēšonys jūsla

`Ctrl+F` i `Ctrl+R` attaisa jūslu redaktora lūgā lūga vītā. Tā meklej, kod rakstat, izceļ kotru sakrytumu ekrānā i var
meklēt ar regularū izteiksmi.

## Puorīt iz rindu

![Lūgs Puorīt iz rindu ar 120, pādejū īraksteitū numeru, sovā rindā](shots/go-to-line.svg)

`Alt+G` vaicoj rindys numeru i nūvītoj kursoru iz itū rindu. Rindys skaita nu 1. Lūgs attaiseidzās ar numeru, kuru
īraksteijot pādejū.

## Molys

![Lūgs Formatiešonys molys: kreisuo mola 0, lobuo mola 72 i rindkūpys īvylkums 4](shots/margins.svg)

*Redaktors > Rindkūpa > Molys* īstata tryus skaitlus, starp kuram strōdoj rindkūpys formatiešona. Jī attīcas viņ iz itū
redaktora lūgu; suokuma vārteibys nu redaktora īstatejumu.

- *Kreisuo mola* ir kolona, nu kuras suokas kotra rinda.
- *Lobuo mola* ir pādejo kolona, kuru rinda var sasnīgt.
- *Rindkūpa* ir kolona, nu kuras suokas rindkūpys pyrmuo rinda.

Kab noformatētu rindkūpu, atzeimojit jū kai bloku i spīdit `Alt+J`, kab izlygynuotu, `Alt+L`, kab pīlygynuotu pi kreisuos
molys, `Alt+R` pi lobuos, voi `Alt+C`, kab centrātu. Vyss bloks teik uzskateits par vīnu rindkūpu.

## Sintaksis izceļšona

Redaktors i skotuojs izkruosoj programys, tymekļa lopys, konfiguracejis faila i daudzu cytu failu tekstu piec tuo, kas
kotra daļa ir. Kuru kruosuojumu fails sajam, nūsaka jō vuords failā `highlight.ini`, a skriptam bez zynoma golotnis
tū nūsaka pyrmuo rinda, pīmāram `#!/bin/sh`: *Īstatejumi > Izceļšonys fails* attaisa itū failu redaktorā.

```ini
[*.conf]
lexer = ini

[*.txt]
lexer = none
autowrap = on
right_margin = 72
```

- Kotra sadaļa ir [faila maska](panels.md#failu-maskys). Pyrmuo sadaļa, kura atbylst failam i nūsauc `lexer`, izavielej
  volūdu; failu, kuru nikuo sadaļa najem, Pygments mieģynoj uzmaneit pats.
- `lexer` nūsauc volūdu tai, kai jū sauc Pygments (`python3 -m pygments -L lexers` paruoda sarokstu). `none` nikuo
  nakruosoj; `auto` lai Pygments uzmanej piec vuorda i satura.
- Sadaļa var ari īstateit redaktora īstatejumus itim failim ar tim vuordim, kurus tī ir `navigator.ini` sadaļā
  `[editor]`: `auto_indent`, `insert_tabs`, `line_numbers`, `soft_wrap`, `autowrap`, `right_margin`, `line_ending` i
  cytim. Kotru jem nu pyrmuos atbylstūšuos sadaļys, kura jū īstata. Paša faila komentari tūs vysus uzskaita. Fails, kurs
  bejs lobuots agrōk, saglobuoj īstatejumus, kuri bīja, kod jū atstuoja.

Vīnam lūgam *Redaktors > Faila tips* (`Ctrl+Shift+H`) izavielej cytu volūdu, a *Redaktors > Īstatejumi > Sintaksis
izceļšona* īslēdz i izslēdz kruosuošonu. Kruosys ir temys.

## Dalāts prīkšskots

*Redaktors > Īstatejumi > Dalāts prīkšskots* (`Ctrl+Shift+P`, voi `‖` apakšejā ramī) ruoda Markdown voi HTML failu
izveidotu pa lobi nu jō teksta, kai jū ruoda `F3` [marķejuma skatejums](viewer.md#kū-ruoda-ipaši), i tur jū
aktualu tam, kū rakstat. Izveidotuo pusa seko tekstam: jōs augša ir tei daļa, kurā ir teksta pyrmuo rinda ekrānā. Vylkit
rindu starp divejom pusem, kab kotru padareitu plotuoku; dubultklikšķs sadala tūs atkon vīnuodi. Īraksts cytim failim ir pelēks.
Fails attaiseidzās atkon ar tū sadalejumu, kuru atstuoju.

![Redaktors Markdown failam: teksts kreisajā pusē, tys pats piezeimju teksts izveidots lobajā pusē](shots/editor-preview.svg)

## Volūdys serveri

Volūdys serveris ir programa, kura saprūt vīnu volūdu -- Python, C, Rust, Go, TypeScript i cytys -- i pasoka, kas nav
kuorteibā ar tekstu, kamēr jū raksta. Kod ir īslēgts *Redaktors > Īstatejumi > Volūdys serveris*, redaktors attaisa
tekstu serverī sovam faila tipam, syuta jam, kū rakstat, i pasvītroj, kū serveris pasoka. Kod ir īslēgti *Rindu numeri*,
zeime pi numera ruoda rindu: kļyuda, breidynuojums voi pīzeime.

Serveris zyna ari vuordus tekstā: kur kotrs ir defināts, kur tys lītuots i kas tys ir.

| Tausteņs | Kū tys dora |
|---|---|
| `Alt+Down` | Puorīt iz nuokamū problemu, riņķī iz pyrmū; jōs zinuojums īsi paruodās |
| `Alt+Up` | Puorīt iz tū, kurs bejs pyrma |
| `F12` | Puorīt iz vītu, kur ir defināts vuords zam kursora, attaisūt jō failu, ja tys ir cyts -- projektā projekta lūga šķierklī; vairokys vītys piedovoj lūgā |
| `Shift+F12` | Vysys vītys, kur lītuots vuords zam kursora, lūgā; izaleseit vīnu, kab puorītu iz jū |
| `Ctrl+Alt+Left` | Atpakaļ iz vītu, nu kurys paņemts pādejais `F12` voi atsauce; vēļreiz iz tū, kurs bejs pyrma |
| `Ctrl+Shift+I` | Kū serveris soka par vuordu zam kursora -- jō tips, dokumentacejis -- pi jō, kolīdz nuokamais tausteņs |
| `Ctrl+Space` | Vuordi, kuri var byut pi kursora, lūgā zam jō; rakstūt saraksts sašaurynojas, `Enter` īlīk izalasātū vīnu sāktā vuorda vītā. Vīns vuords īt īškā uzreiz |
| `Ctrl+Shift+Space` | Izaicynuojums, kurā ir kursors: jō parametri, tys, kuru raksta, izdalāts |
| `Ctrl+Alt+L` | Noformatēt tekstu tai, kai dora serveris: īvylkumi, tukšumi, rindu pōrnasumi. Ja ir atzeimuots bloks, viņ jō rindys, ja serveris var |
| `Shift+F6` | Puorsaukt vuordu zam kursora: vaicoj jauno vuordu, tod izmaina jū vysur, kur tys lītuots |
| `Alt+Enter` | Kū serveris piedovoj dareit itymā vītā -- izlobuot problemu zam kursora, sakuortuot īvazuma -- lūgā; izaleseit vīnu, kab jū izpildeitu |

Tys, kū itī izmaina, izmainejās redaktorā, nikod tīši diskā: fails, kuru izmaina sasnādz i kurs nav attaiseits, teik
attaiseits sovā lūgā, ar izmainātū tekstu, bet nasaglobuots, tai ka varat jū apskateit i saglobuot -- voi atsaukt tī,
pa vīnam solim kotram failam. Pabeigšona, kurai vajag īvazuma, atnas ari jū, tymā pat atsaukšonys solī.

Daļa nūteik pate, kamēr rakstat: pa `.` attaiseidzās vuordu lūgs, a pa `(` izaicynuojuma parametri paruodās pi kursora i
seko jums nu vīna da ūtra, kamēr rakstat komatus -- kuras rokstzeimes itū dora, izalasa serveris.

Vysi jī ir *Redaktors > Volūdys serveris* i, ar lobū klikšķi tekstā, *Volūdys servera reiki*, kopā ar *Problemys...*
(`Ctrl+Alt+P`), kura lūgā uzskaita vysys problemys, nu kurom izavielēt vīnu. Pelis uzturēšona uz pasvītrota vuorda ari
paruoda jō zinuojumu. `Ctrl+Shift+I` i `Ctrl+Shift+Space` sasnādz Navigator viņ terminalī, kurs runoj kitty tastatiuras
protokolu; cytur lītojit izvieļni.

Īstatejums ir izslēgts jaunam redaktoram; *Volūdys serveris* *Īstatejumi > Konfiguraceja > Redaktors/Skotuojs* īslēdz jū
vysim. Kurs serveris darbojas kuram failam, nūsauc `lsp.ini` pi `navigator.ini`, kuru attaisa *Īstatejumi >
Volūdys serveru fails*:

```ini
[*.py;*.pyi]
command = pylsp
language = python
roots = pyproject.toml;setup.py;.git
```

- Kotra sadaļa ir [faila maska](panels.md#failu-maskys); pyrmuo, kura atbylst failam, izavielej serveri.
- `command` ir servera komandrinda. Tukša voi `none` nūzeimoj, ka itim failim servera nav.
- `language` ir volūdys vuords, kai jū zyna serveri.
- `roots` nūsauc failus voi mapes, kuri nūzeimoj projekta augšejū mapi, meklejūt nu faila mapes iz augšu. Serveris teik
  paleists vīnu reizi kotram projektam i kūpeigi lītuots vysim jō failim, i apstoj minūti piec tuo, kod aiztaiseits
  pādejais jō fails.

Failā ir uzskaiti izplatītī serveri: `pylsp`, `clangd`, `rust-analyzer`, `gopls`, `typescript-language-server`,
`bash-language-server`, `lua-language-server` i `jdtls`. Jī nav Navigator daļa: instalejit tūs, kurus gribit.
Par neinstaletu pasoka vīnu reizi, kod fails pyrmū reizi jū pīprosa. Serverī attaisa viņ diskā esūšus failus; fails
attuoluos diskā voi arhivā teik lobuots kai agrōk.

## Projekti

![Projekts: jō mapes kūks kreisajā pusē, divi faili šķierklis i otrā faila teksts](shots/project.svg)

*Fails > Projekti > Attaiseit...* izavielej mapi nu [kūka](trees.md#direktorejis-maiņa) i attaisa jū kai projektu:
redaktora lūgu ar mapes failim kūkā kreisajā pusē i šķierkli kotram attaiseitam failam virs teksta. Mape var byut diskā
voi jebkur, kur sasnādz paneļs, pīmāram SFTP serverī, arhivā voi konteinerī; fails nu cyta diska teik atvests i
nūlikts atpakaļ, kod jū saglobuojat, kai to dora `F4` tī.

| Tausteņs voi pele | Kū tys dora |
|---|---|
| `Enter` voi dubultklikšķs iz faila kūkā | Attaiseit jū šķierklī voi izvest jō šķierkli uz prīkšu |
| `Enter` iz direktorejis, `+`, `-` | Attaiseit voi aiztaiseit zaru |
| `Alt+F1` | Puorīt starp kūku i tekstu |
| `Ctrl+Tab`, `Ctrl+Shift+Tab` | Nuokamais šķierklis, tys, kurs bejs pyrma |
| Klikšķs iz šķierkļa | Ruodeit jō failu |
| Klikšķs iz šķierkļa `×` | Aiztaiseit jū; ja teksts bejs maineits, pyrma tam vaicoj |
| Šķierkļa vylkšona | Puorvītuot jū pa joslu |
| Lobuo klikšķs iz šķierkļa | *Slēgt*, *Slēgt vysus*, *Slēgt cytus* |
| Rindys starp kūku i tekstu vylkšona | Padareit kūku plotuoku voi šaurōku; dubultklikšķs atgrīž jū |
| `Ctrl+R`, `Ctrl+H` kūkā | Puorlasīt kūku; ruodeit voi slēpt dot-failus |

Kotrs šķierklis saglobuoj sovu kursoru, bloku, marķīrus i atsaukšonu, i `F2`, meklēšona i izvieļnis *Redaktors*
strōdoj ar ruodeitū šķierkli. `Ctrl+F2` saglobuoj kotru maineitū šķierkli. Lūga aiztaisēšona vaicoj par kotru maineitū
failu pa kuortai.

*Fails > Projekti > Saroksts...* uzskaita agrōk attaiseitūs projektus, jaunuokūs pyrmūs, kai dora saroksts ar agrōk
lobuotajim failim (`Space` piespīž vīnu, `Delete` aizmyrst). Projekts attaiseidzās atkon tai, kai jū atstuoja: jō
šķierkli, ruodeitais, kotra faila vīta, kūka plotums i jō attaiseitī zari. Pādejī pīci attaiseitī projekti ir uzskaiti
ari pošys izvieļnis *Projekti* beigūs, numaruoti nu `1` da `5`.
