# Skotuojs

`F3` ruoda failu zam kursora, juo namainūt. Skotuojs attaisa failu uzreiz, lai cik leels tys byutu.

![Skotuojs ar Python failu: teksts ir krosuots, vīta failā ir radzama apakšejā rūmī](shots/viewer.svg)

## Taustini

| Tausteņs | Kū tys dora |
|---|---|
| `Up`, `Down`, `PgUp`, `PgDn` | Ritynoj |
| `F2` | Puornese garys rindys voi puorstoj tuos nest |
| `F4` | Puorslēdz storp tekstu, heksu un dumpu |
| `F5` | Īt iz adresi |
| `F6` | Moina rokstzeimu filtru |
| `F7` | Meklej; `Shift+F7` meklej vēļreiz, `Ctrl+F7` atpakaļ |
| `Shift+F3` | Ruoda Markdown, HTML voi līdzeigu failu atveiduotu voi kai olūtu |
| `Shift+F4` | Lobuoj failu |
| `Shift+F5` | Saglobuoj failu ar cytu vuordu |
| `Shift+F6` | Izavielej kodiejumu, kurā teksts teik laseits |
| `Ctrl+T` | Seko augūša faila golam |
| `Ctrl+G` | Ruoda viņ tuos rindys, kas atbylst tekstam |
| `Alt+PgDn` | Ruoda agrok skateitū failu sarokstu |
| `Esc`, `F3` | Slēdz skotuoju |

![Tys pats fails heksa režimā: nūbīde, baiti un rokstzeimis, kuras tī ir](shots/viewer-hex.svg)

Tuos pošys komandys ir izvēlnī *Skateit*, kas ir izvieļnis joslā, kamēr skotuojs ir attaiseits.

Heksa režimā var maineit baitus: raksti pōri tīm heksadecimalus ciporus voi nūspīd `Tab` un raksti rokstzeimis.
`Shift+F2` īraksta puormainis failā.

## Faila attaisīšona

| Tausteņs voi īraksts | Kū tys dora |
|---|---|
| `F3`, *Fails > Skateit > Kai ir* | Ruoda failu zam kursora tai, kai juo veids ir radzams vysalobuok, sk. zamuok |
| `Alt+F3`, *Fails > Skateit > Alternativi skateit* | Ruoda juo Navigator skotuojā, nikod na kai tabulu, arhivu voi ar `viewers.ini` programu |
| *Fails > Skateit > Kai tekstu*, *Kai Hex* | Attaisa skotuoju teksta voi heksa režimā |
| *Fails > Skateit > Kai datubazi* | Attaisa dBase voi SQLite failu kai [tabulu](#tabulys), lai kai tys byutu saukts |
| *Fails > Skateit > Kai izkluojlopu* | Attaisa CSV voi TSV failu kai tabulu |
| *Fails > Skateit > Attaiseit* | Ruoda failu, kuru izavielej [faila lūgā](dialogs.md#faila-izavieleišona), failu pōrvaldnīka navajadzēs |
| `Alt+PgDn` | Ruoda failu nu agrok skateitu failu saroksta |

`F3` attaisa dBase, SQLite voi CSV failu kai tabulu un īt arhivā iekškā, kai `Enter`. Cytaiž, ka `viewers.ini` failam nūruoda programu, tuo programa
juo ruoda ([failu asociacejis](user-menu.md#failu-asociacejis)); cytaiž ruoda Navigator skotuojs. Ka sistemys īstatejumu [Sistema](settings.md#sistema) lopā
nūjimts atzeimi *Īškejais skotuojs*, `F3` palaiž `viewers.ini` programu, cytaiž `$PAGER`.

`F3` uz direktorejis saskaita vysa, kas tymā ir, lelumu.

## Kū ruoda ipaši

Dažus failus ruoda na kai tekstu, bet cytaiž. `Shift+F3` voi *Skateit > Atveiduot marķiejumu* puorslēdz storp tū un faila pošu tekstu; zeime
apakšejā rūmī, pīmāram `{Markdown}`, ir puorsvytruota, kamēr radzams teksts, un klikšķs uz jōs puorslēdz tai pat.

![Markdown fails, rōdeits kai lopa: pasvytruots viersroksts, rindkopa, saraksts ar aplim un tabula, un {Markdown} apakšejā rūmī](shots/markup-view.svg)

- **Markdown un HTML** teik rōdeiti kai lopa: viersroksti, saraksti, tabulys, citati un kodu bloki ir izkōrtuoti,
  rindkopys saguldeitys pa lūga plotumu. Termināls var attaiseit saiti lopā.
  Meklešona ar `F7` meklej faila pošā tekstā un ruoda vītu lopā.
- Ar [spraudni](plugins.md) *documents* **reStructuredText, EPUB, Word un OpenDocument faili** ari teik rōdeiti kai lopa, a **PDF**
  kai teksts, lopu pa lopai: attāli tymā teik izlaisti, un `F7` PDF tekstu naatrūn, jo tys ir
  saspīsts failā.
- **ANSI muoksla** (`.ans`) teik zeimāta juos pošys kruosuos, kai juo zeimēja DOS ekrans voi BBS: kodu lopys 437 bloki
  i lineji, sešpadsmit VGA kruosys i kursora puorvītuojumi. `Shift+F3` tuo vītā ruoda juos vadeibys kodus.
- **Attāls** teik zeimāts kai attāls terminālā, kas var zeimēt, ar kitty grafikys protokolu voi sixel. Lelokajai daļai
  attālu vajag Python pakotni Pillow (`pip install navigator-fm[images]`);
  bez jōs zeimej viņ PNG kitty terminālā. Cytur ruoda attāla baitus. `--graphics` [komandrindā](command-line.md#kruosys-un-rokstzeimis) pasaka, kū
  termināls var, ka juo vaicuošona nasasokās.
- **JSON, YAML, TOML, XML un īstatejumu sarokstu faili** attaisās kai teksts, un `Shift+F3` ruoda tūs kai [datu
  kūku](#datu-kūks).
- **dBase, SQLite un CSV faili** attaisās kai īrakstu [tabula](#tabulys) sovā lūgā.

Fails, kas leluoks par 4 MB, voi attāls, kas leluoks par 64 MB, teik rōdeits kai teksts. Īstatejumu
[Skotuoja tipi](settings.md#skotuoja-tipi) pasaka, kuri veidi teik rōdeiti ipaši un pa kurom failu maskom.

## Uotrais apsavērums

`Ctrl+Q` ruoda failu zam kursora ūtra paneļa vītā un seko kursoram, kad tys kustās. `Tab`
puorceļ tausteņu iz apsavērumu, kur struoduoj skotuoja taustini.

![Uotrais apsavērums pa labi paneļa vītā: LICENSE faila teksts, kuru kursors ruoda kreisajā paneli](shots/quick-view.svg)

## Meklēšona

`F7` meklej failā. `Shift+F7` meklej vēļreiz un `Ctrl+F7` meklej atpakaļ.

![Skotuoja meklēšonys lūgs: teksts, tys pats teksts kai heksa baiti, opcejis un virzīņs](shots/viewer-find.svg)

- *Meklēt* ir teksts, kū meklēt. *Heks* ir tei pati meklēšona, uzraksteita kai baiti heksa cipuros; raksti tymā
  rindā, kura vairuok der tam, kū meklej.
- *Reģistrjuteigs* škir lelūs burtus nu mozajim.
- *Vasali vuordi* izlaiž tekstu, kur tys ir garuoka vuorda daļa.
- *Virzīņs*: *Iz prīkšu* iz faila gola voi *Atpakaļ* iz juo suokumu.

Leluoka faila meklēšonā ruoda progresu, un *Aptureit*, `Esc` voi `Enter` tū beidz.

## Īt iz adresi

`F5` heksa režimā vaicoj *Adrese*, vītu failā, uzraksteitu heksā, un ruoda failu nu tuos vītys.

## Rindu filtrs

`Ctrl+G` voi *Skateit > Filtrēt rindys* ruoda viņ tuos rindys, kuruos ir teksts.

![Filtrēt rindys lūgs: teksts error un opcejis Regularuo izteiksme, Reģistrjuteigs un Apgrīzt](shots/filter-lines.svg)

- *Regularuo izteiksme* ņem tekstu kai regularū izteiksmi.
- *Reģistrjuteigs* škir lelūs burtus nu mozajim.
- *Apgrīzt (naatbylstūšuos rindys)* ruoda rindys, kuruos tuo nav.

## Datu kūks

`Shift+F3` uz JSON, YAML, TOML, XML voi īstatejumu saroksta faila ruoda juo datus kai kūku, un vēļreiz `Shift+F3` atgrīž
pi teksta. Apakšejuo rinda ir mezgla, kuram kursors stuov, ceļš.

![JSON faila datu kūks: tuo atslāgys un vierteibys, attaiseiti zori panels un servers un .panels, kursora mezgla ceļš, apakšā](shots/data-tree.svg)

| Tausteņs | Kū tys dora |
|---|---|
| `F7` | Meklej atslāgys un vierteibys; `Shift+F7` meklej vēļreiz |
| `Ctrl+S` | Atrūn atslāgu, kai tū raksti |
| `Ctrl+Ins` | Kopej mezgla ceļu iz storpliktuvi |
| `Ctrl+Shift+C` | Kopej mezgla vierteibu iz storpliktuvi |
| `Shift+F4` | Lobuoj failu |
| `Esc` | Slēdz lūgu |

Izvieļnē *Dati* ir tuos pošys komandys un *Izvērst vysu*.

## Tabulys meklēšona

`F7` tabulā meklej tekstu īrakstūs. `Shift+F7` atkuortoj meklēšonu.

- *Teksts meklēšonai* ir teksts, kū meklēt.
- *Reģistrjuteigs* škir lelūs burtus nu mozajim.
- *Apgabals*: *Kursora laukā* meklej viņ tymā škiltuvē, kur ir kursors, *Vysūs laukūs* vysuos škiltuvēs.
- *Virzīņs*: *Iz prīkšu* nu kursora iz pādejū īrakstu, *Atpakaļ* iz pyrmū, voi *Nu suokuma* nu pyrmuo
  īraksta.

## Tabulys

dBase, SQLite voi CSV fails attaisās kai īrakstu tabula.

![CSV fails kai tabula: viersrokstu rinda ar pīcom škiltuvem un aseņi īraksti, un 1/8 apakšejā rūmī](shots/table-view.svg)

- `F2` ruoda tabulys struktūru: juos laukus un tūs tipus.
- `F3` uz memo lauka ruoda memo tekstu lūgā, kur struoduoj skotuoja taustini.
- `F6` uz SQLite faila vaicoj *Vaicuojums*. Teik izpildeits viņ lasūšs vaicuojums; fails nikod nateik maineits.
- `Shift+F6` uz CSV voi TSV faila nūsoka, kai tys teik škiļts škiltuvēs: *Atdaleituojs* (*Komats*, *Semikols*,
  *Tabulaceja*, *Vertikala streipa* voi *Cyts* ar blakus nūrakstetū rokstzeimi), vai *Pyrmuo rinda ir viersroksts*, un
  *Kodiejums*.
