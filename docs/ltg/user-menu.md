# Lītuotuoja izvieļne i failu asociacejis

## Lītuotuoja izvieļne

`F2` attaisa tovu pošu komandu izvieļni. Navigator meklej failu ar vuordu `.navigator-menu.ini` paneļa direktorejā i
vysuos direktorejuos augšpusē; tei ir *lokaluo* izvieļne. Ka tuo nav, lītoj *globaluo*,
`menu.ini` Navigator konfiguracejis direktorejā.

![Lītuotuoja izvieļne, kuru Navigator atnas leidza: četrys komandys i pīci apakšizvieļnis](shots/user-menu.svg)

Izvieļnī `F2` puorslēdz storp lokaluo i globaluo izvieļni, a `F4` attaisa redaktorā tū, kura ir ruodeita.
*Īstatejumi > Globaluo izvieļne* i *Lokaluo izvieļne* tuos pošys lobuoj.

### Izvieļnis raksteišona

```ini
# A comment
~S~how the file = less !.!

[Archive]
~P~ack this file = tar czf !.tar.gz !.!
-
~L~ist = tar tf !.!
```

- `Caption = command` ir īraksts. Rindys ar atkuopi zam tuo ir vēļ komandys tam pašam īrakstam.
- `[Name]` suoc apakšizvieļni, a `[Name/Inner]` apakšizvieļni tuos vydā.
- Rinda viņ ar `-` ir atdaleituojs.
- `~` pyrms burta dora tū par īraksta ātruo tausteni. Nūsaukums, kas suokās ar `F1` leidz `F12` i tukšumu, teik izavielāts
  ar tū tausteni.

Šitī nūruoda failu zam kursora aktivajā panelī:

| Tu roksti | Kas tys kļyust |
|---|---|
| `!` | Vuords bez paplašynuojuma |
| `.!` | Paplašynuojums ar punktu |
| `!.!` | Vysa vuords |
| `!\` | Direktoreja, beidzūt ar `/` |
| `!/` | Direktoreja, bez beiguma `/` |
| `!!` | Vīns `!` |

Tuos pošys ar `$` `!` vītā nūruoda failu ūtrajā panelī, tuodēļ sovam `$` roksti `$$`. `%1` ir fails, kas satur
aktivuo paneļa atzeimuotūs vuordus, a `%2` ūtra paneļa atzeimuotūs vuordus.

`%3` leidz `%9` ir vuordi, kurus tev vaicoj, kod īraksts teik izpyldeits. Rinda `<Title` dūd vaicuojumam
nūsaukumu, a `<=text` īraksta atbiļdi, nu kuras suokt.

Vuordi teik citēti čaulai, kur tys vajadzeigs, tuodēļ nalīc ap tim pēdiņys. Komandys struoduoj
konsules čaulā, kai tu byutu tūs uzraksteis.

## Failu asociacejis

Pīci vēļ faili konfiguracejis direktorejā nūsoka, kai teik apstruodoti vysa veida faili. Kotrā ir sadaļa
iz kotru failu masku.

| Fails | Kū tys nūsoka | Lobuoj nu |
|---|---|---|
| `extensions.ini` | Kū `Enter` izpylda failam | *Īstatejumi > Paplašynuojumu fails* |
| `viewers.ini` | Kū `F3` palaiž skotuoja vītā | *Īstatejumi > Skotuoji* |
| `editors.ini` | Kū `F4` palaiž redaktora vītā | *Īstatejumi > Redaktori* |
| `quickrun.ini` | Kū palaiž `Ctrl+Shift+F1` leidz `Ctrl+Shift+F10` | *Īstatejumi > Uotruos palaišonys fails* |
| `highlight.ini` | Kai redaktors i skotuojs kruosoj failu, i redaktora opcejis tam | *Īstatejumi > Izceļšonys fails* |

`Alt+F3` vysod lītoj Navigator pošu skotuoju. `Alt+F4` lītoj `editors.ini` programu, kamār `F4` lītoj Navigator
redaktoru, i ūtraiž; sk. [redaktoru](editor.md#faila-attaiseišona). Kotrs fails pyrmū reizi, kod Navigator suokās, teik īraksteits ar pīmārim.
`highlight.ini` ir apraksteits sadaļā [Sintaksis izceļšona](editor.md#sintaksis-izceļšona).
