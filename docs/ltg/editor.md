# Redaktors

`F4` attaisa failu zam kursora redaktorā. Kotra komanda ir ari izvieļnī *Redaktors*, kura ir izvieļnis joslā, kamār ir
attaiseits redaktors.

![Redaktors Python failam: teksts izkruosots, a apakšejā ramī ir rinda, kolona, rindu beigys i kodiejums](shots/editor.svg)

## Tausteni

| Tausteņs | Kū tys dora |
|---|---|
| `F2` | Saglobuot |
| `Shift+F2` | Saglobuot zam cyta vuorda |
| `Ctrl+F4` | Aiztaisa redaktoru; ka teksts bejs maineits, pyrma tam vaicoj |
| `Alt+Backspace` | Atsaukt |
| `Alt+Shift+Backspace` | Atkuortuot |
| `Ctrl+Y` | Dzēst rindu |
| `Ctrl+Backspace` | Dzēst vuordu pa kreisi |
| `Ctrl+N` | Īlikt rindu |
| `F7`, `Ctrl+F7` | [Meklēšona i aizstuošona](#meklēšona-i-aizstuošona) |
| `Alt+G` | [Puorīt iz rindu](#puorīt-iz-rindu) |
| `Alt+PgUp` | Saroksts ar agruok lobuotajim failim |

## Faila attaiseišona

| Tausteņs voi īraksts | Kū tys attaisa |
|---|---|
| `F4` | Failu zam kursora |
| `Alt+F4`, `Ctrl+K`, *Fails > Lobuot > Alternativi lobuot* | Failu zam kursora ūtrā redaktorā: sk. zam |
| `Shift+F4`, *Fails > Lobuot > Lobuot jaunu failu* | Failu, kuru nūsaucit [faila lūgā](dialogs.md#faila-izavieleišona). Vuords, kura vēļ nav, teik izveiduots, kod saglobuojat |
| *Fails > Lobuot > Attaiseit...* | Failu, kuru izalaseit faila lūgā, bez faila puorvaldnīka. Vuords, kura vēļ nav, teik izveiduots, kod saglobuojat |
| `Alt+PgUp` | Failu nu saroksta ar agruok lobuotajim failim |

`F4` lītoj Navigator redaktoru, a *Alternativi lobuot* cytu programu: tū, kuru failam nūsauc `editors.ini`
([failu asociacejis](user-menu.md#failu-asociacejis)), a ka tuos nav, terminalī īstateitū redaktoru sarokstu, pīmāram
`vim` voi `nano`, i izalasātais dorbojās sovā lūgā. Ka [Sistemys](settings.md#sistema) īstatejumu lopā nūjimta atzeime
*Īškejais redaktors*, tausteni mainuos vītom: `F4` paleidž programu nu `editors.ini`, a ka tuos nav, `$EDITOR`, a
*Alternativi lobuot* lītoj Navigator redaktoru. `Ctrl+K` ir tamdēļ, ka daudzi lūgu puorvaldnīki aiztaisa terminalu ar
`Alt+F4`.

`F4` iz direktorejis attaisa juos [faila atributus](file-operations.md#faila-atributi).

Fails, kurs bejs lobuots agruok, attaisejas tī, kur jū atstuoju.

## Bloki i storpliktuve

Turit `Shift`, puorvītojūt kursoru, voi vylkit ar peli, kab atzeimuotu bloku.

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

[Kopiešona i īlimšona](clipboard.md) skaidroj, kuri kopiešonys i īlimšonys tausteni dorbojās kurā terminalī.

Apakšizvieļnis *Īstatejumi* puorslēdz ituo lūga uzvedeibu, pīmāram automatisku īsprīžšonu, rindu numerus i sintaksis
izceļšonu. Ar kū suoksīs jauns redaktors, īstata [Redaktors/Skotuojs](settings.md#redaktorsskotuojs) īstatejumu lopā.

## Meklēšona i aizstuošona

`F7` meklej tekstu, a `Ctrl+F7` aizstoj jū. `Shift+F7` atkuorto pādejū meklēšonu, aizstuošonu īskaitūt.

Lūgs attaiseidzās ar pīņāmumu, kū jyus meklejit: atzeimuotais teksts, ka tys ir vīnā rindā, a cytaiž vuords zam
kursora.

![Redaktora aizstuošonys lūgs: meklējamais teksts, jaunais teksts, īstatejumi, virzīņs, apgabals i suokums](shots/editor-replace.svg)

- *Meklēt* ir teksts, kuru meklēt. `Down` itymā rindā attaisa agruokū meklēšonu viesturi.
- *Jauns*, aizstuojūt, ir tys, kū īlikt juo vītā.

### Īstatejumi

- *Reģistrjuteigs* škir lelūs burtus nu moziejim.
- *Viņ vasali vuordi* nūlaiž sakrytumu, kurs ir garuoka vuorda daļa.
- *Pavaicuot aizstuojūt* vaicoj pyrma kotrys aizstuošonys: *Jā*, *Nā*, *Vysus* šytai i vysom tuoluokajom, voi *Atceļt*.

### Kur meklēt

- *Virzīņs*: *Puorsyutejumi* iz teksta beigom voi *Atpakaļ* iz juo suokumu.
- *Apgabals*: *Globali* meklej vysā tekstā, *Atlaseits teksts* viņ atzeimuotajā blokā.
- *Suokums*: *Nu suokuma* suok nu apgabala suokuma, *Nu kursora* nu kursora.

### Aizstuošona

*OK* aizstoj pyrmū sakrytumu. *Aizstuot vysus* aizstoj kotru i pasoka, cik tyka aizstuoti. Kotru aizstuošonu var atsaukt
atseviški.

### Meklēšonys jūsla

`Ctrl+F` i `Ctrl+R` attaisa jūslu redaktora lūgā lūga vītā. Tei meklej, kod rakstat, izceļ kotru sakrytumu ekranā i var
meklēt ar regularū izteiksmi.

## Puorīt iz rindu

![Lūgs Puorīt iz rindu ar 120, pādejū īraksteitū numeru, sovā rindā](shots/go-to-line.svg)

`Alt+G` vaicoj rindys numeru i nūvītoj kursoru iz itū rindu. Rindys skaita nu 1. Lūgs attaiseidzās ar numeru, kuru
īraksteijot pādejū.

## Molys

![Lūgs Formatiešonys molys: kreisuo mola 0, lobuo mola 72 i rindkūpys īvylkums 4](shots/margins.svg)

*Redaktors > Rindkūpa > Molys* īstata tryus skaitlus, storp kuram struodoj rindkūpys formatiešona. Jī attīcas viņ iz itū
redaktora lūgu; suokuma vārteibys nu redaktora īstatejumu.

- *Kreisuo mola* ir kolona, nu kuras suokas kotra rinda.
- *Lobuo mola* ir pādejo kolona, kuru rinda var sasnīgt.
- *Rindkūpa* ir kolona, nu kuras suokas rindkūpys pyrmuo rinda.

Kab nūformatātu rindkūpu, atzeimojit jū kai bloku i spīdit `Alt+J`, kab izlygynuotu, `Alt+L`, kab pīlygynuotu pi kreisuos
molys, `Alt+R` pi lobuos, voi `Alt+C`, kab centrātu. Vyss bloks teik uzskateits par vīnu rindkūpu.

## Sintaksis izceļšona

Redaktors i skotuojs izkruosoj programys, tymekļa lopys, konfiguracejis faila i daudzu cytu failu tekstu piec tuo, kas
kotra daļa ir. Kuru kruosuojumu fails sajam, nūsaka juo vuords failā `highlight.ini`, a skriptam bez zynoma golotnis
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
  cytim. Kotru jem nu pyrmuos atbylstūšuos sadaļys, kura jū īstata. Poša faila komentari tūs vysus uzskaita. Fails, kurs
  bejs lobuots agruok, saglobuoj īstatejumus, kuri bīja, kod jū atstuoja.

Vīnam lūgam *Redaktors > Faila tips* (`Ctrl+Shift+H`) izavielej cytu volūdu, a *Redaktors > Īstatejumi > Sintaksis
izceļšona* īslēdz i izslēdz kruosuošonu. Kruosys ir temys.
