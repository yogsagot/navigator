# Ulanyjy menýusy we faýl baglanyşyklary

## Ulanyjy menýusy

`F2` öz buýruklaryňyzyň menýusyny açýar. Navigator paneliň bukjasynda we onuň ýokarsyndaky her bukjada `.navigator-menu.ini`
atly faýly gözleýär; ol *ýerli* menýu. Ol ýok bolsa, Navigator-yň konfigurasiýa bukjasyndaky `menu.ini` bolan *umumy* menýu ulanylýar.

![Navigator bilen gelýän ulanyjy menýusy: dört buýruk we bäş submenýu](shots/user-menu.svg)

Menýuda `F2` ýerli we umumy menýunyň arasynda çalyşýar, `F4` bolsa görkezilen menýuny redaktorda açýar.
*Parametrler > Umumy menýuny kesgitlemek* we *Ýerli menýuny kesgitlemek* hem olary düzedýär.

### Menýu ýazmak

```ini
# A comment
~S~how the file = less !.!

[Archive]
~P~ack this file = tar czf !.tar.gz !.!
-
~L~ist = tar tf !.!
```

- `Caption = command` element. Onuň aşagyndaky gyşarnyňly setirler şol element üçin goşmaça buýruklar.
- `[Name]` submenýuny, `[Name/Inner]` onuň içindäkini başlaýar.
- Diňe `-` bolan setir aýryjy.
- Harpyň öňündäki `~` ony elementiň gyzgyn düwmesi edýär. `F1`-den `F12`-ä çenli we boşluk bilen başlaýan ýazgy şol düwme bilen saýlanýar.

Bular işjeň panelde kursoryň astyndaky faýly aňladýar:

| Ýazýarsyňyz | Ol bolýar |
|---|---|
| `!` | Giňeltmesiz at |
| `.!` | Nokady bilen giňeltme |
| `!.!` | Doly at |
| `!\` | `/` bilen gutarýan bukja |
| `!/` | Soňky `/`-syz bukja |
| `!!` | Bir `!` |

`!`-iň ýerine `$` bilen şol bir zatlar beýleki paneldäki faýly aňladýar, şonuň üçin öz `$`-ňyz üçin `$$` ýazyň. `%1`
işjeň paneliň bellenen atlaryny sanaýan faýl, `%2` bolsa beýleki paneliňkileri.

`%3`-den `%9`-a çenli elementiň işleýän wagty soralýan sözler. `<Title` setiri soraga at berýär, `<=text` bolsa
başlamak üçin jogap ýazýar.

Atlar zerur ýerinde şel üçin dyrnaklanýar, şonuň üçin olaryň daşyna dyrnak goýmaň. Buýruklar konsoldaky şelde, siz ýazan ýaly işleýär.

## Faýl baglanyşyklary

Konfigurasiýa bukjasyndaky ýene bäş faýl her faýl görnüşiniň nähili işlenýänini aýdýar. Her birinde faýl maskasy üçin bir bölüm bar.

| Faýl | Näme kesgitleýär | Haýsydan düzedilýär |
|---|---|---|
| `extensions.ini` | `Enter` faýl üçin näme işledýär | *Parametrler > Giňeltmeler faýlyny düzetmek* |
| `viewers.ini` | `F3` görüjiniň ýerine näme işledýär | *Parametrler > Görüjiler* |
| `editors.ini` | `F4` redaktoryň ýerine näme işledýär | *Parametrler > Redaktorlar* |
| `quickrun.ini` | `Ctrl+Shift+F1`-den `Ctrl+Shift+F10`-a çenli näme işledýär | *Parametrler > Çalt işletme faýlyny düzetmek* |
| `highlight.ini` | Redaktor we görüji faýly nähili reňklýär we onuň üçin redaktoryň opsiýalary | *Parametrler > Bölmek faýlyny düzetmek* |

`Alt+F3` hemişe Navigator-yň öz görüjisini ulanýar. `Alt+F4` `editors.ini`-niň programmasyny ulanýar, `F4` bolsa Navigator-yň
redaktoryny, we tersine; seret [redaktor](editor.md#faýl-açmak). Her faýl Navigator ilkinji gezek başlanda
mysallar bilen ýazylýar. `highlight.ini` [Sintaksisi
bellemek](editor.md#sintaksis-bölmegi) bölüminde beýan edilýär.
