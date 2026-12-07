# Lītuotuoja izvēlne un failu asociacejis

## Lītuotuoja izvēlne

`F2` attaisa tovu pošu komandu izvēlni. Navigator meklej failu ar vuordu `.navigator-menu.ini` paneļa direktorejā un
vysuos direktorejuos augšpusē; tei ir *lokaluo* izvēlne. Ka tuo nav, lītoj *globaluo*,
`menu.ini` Navigator konfiguracejis direktorejā.

![Lītuotuoja izvēlne, kuru Navigator atnas lidzi: četras komandys un pīci apakšizvēlnis](shots/user-menu.svg)

Izvēlnī `F2` puorslēdz storp lokaluo un globaluo izvēlni, a `F4` attaisa redaktorā tū, kura ir rōdeita.
*Īstatejumi > Globaluo izvēlne* un *Lokaluo izvēlne* tuos pošys lobuoj.

### Izvēlnis rakstišona

```ini
# A comment
~S~how the file = less !.!

[Archive]
~P~ack this file = tar czf !.tar.gz !.!
-
~L~ist = tar tf !.!
```

- `Caption = command` ir īraksts. Rindys ar atkuopi zam tuo ir vēļ komandys tam pašam īrakstam.
- `[Name]` suoc apakšizvēlni, a `[Name/Inner]` apakšizvēlni tuos vydā.
- Rinda tikai ar `-` ir atdaleituojs.
- `~` pyrms burta dora tū par īraksta ātruo taustini. Nūsaukums, kas suokās ar `F1` leidz `F12` un tukšumu, teik izavielāts
  ar tū taustini.

Šitī nūruoda failu zam kursora aktivajā panelī:

| Tu raksti | Kas tys kļuust |
|---|---|
| `!` | Vuords bez paplašynuojuma |
| `.!` | Paplašynuojums ar punktu |
| `!.!` | Vysa vuords |
| `!\` | Direktoreja, beidzūt ar `/` |
| `!/` | Direktoreja, bez beiguma `/` |
| `!!` | Viens `!` |

Tuos pošys ar `$` `!` vītā nūruoda failu ūtrajā panelī, tuodēļ sovam `$` raksti `$$`. `%1` ir fails, kas satur
aktivuo paneļa atzeimōtūs vuordus, a `%2` ūtra paneļa atzeimōtūs vuordus.

`%3` leidz `%9` ir vuordi, kurus tev vaicoj, kad īraksts teik izpildeits. Rinda `<Title` duod vaicuojumam
nūsaukumu, a `<=text` īraksta atbildi, nu kuras suokt.

Vuordi teik citēti čaulai, kur tys vajadzeigs, tuodēļ nalīc ap tiem pēdeņys. Komandys struoduoj
konsules čaulā, kai tu byutu tūs uzraksteis.

## Failu asociacejis

Pīci vēļ faili konfiguracejis direktorejā nūsoka, kai teik apstruodoti vysa veida faili. Kotrā ir sadaļa
uz kotru failu masku.

| Fails | Kū tys nūsoka | Lobuoj nu |
|---|---|---|
| `extensions.ini` | Kū `Enter` izpilda failam | *Īstatejumi > Paplašynuojumu fails* |
| `viewers.ini` | Kū `F3` palaiž skotuoja vītā | *Īstatejumi > Skotuoji* |
| `editors.ini` | Kū `F4` palaiž redaktora vītā | *Īstatejumi > Redaktori* |
| `quickrun.ini` | Kū palaiž `Ctrl+Shift+F1` leidz `Ctrl+Shift+F10` | *Īstatejumi > Uotruos palaišonys fails* |
| `highlight.ini` | Kai redaktors un skotuojs krosoj failu, un redaktora opcejis tam | *Īstatejumi > Izceļšonys fails* |

`Alt+F3` vysod lītoj Navigator pošu skotuoju. `Alt+F4` lītoj `editors.ini` programu, kamēr `F4` lītoj Navigator
redaktoru, un otraiž; sk. [redaktoru](editor.md#faila-attaiseišona). Kotrs fails pyrmū reizi, kad Navigator suokās, teik īraksteits ar piemāriem.
`highlight.ini` ir apraksteits sadaļā [Sintaksis izceļšona](editor.md#sintaksis-izceļšona).
