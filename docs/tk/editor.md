# Redaktor

`F4` kursoryň astyndaky faýly redaktorda açýar. Her buýruk, redaktor açyk bolsa menýu zolagynda görünýän *Redaktor*
menýusynda hem bar.

![Python faýlyndaky redaktor: reňklenen tekst, aşaky çarçuwada setir, sütün, setir soňy we kodlama](shots/editor.svg)

## Düwmeler

| Düwme | Näme edýär |
|---|---|
| `F2` | Ýazýar |
| `Shift+F2` | Başga at bilen ýazýar |
| `Ctrl+F4` | Redaktory ýapýar; tekst üýtgedilen bolsa öňürti soraýar |
| `Alt+Backspace` | Yzyna alýar |
| `Alt+Shift+Backspace` | Gaýtadan edýär |
| `Ctrl+Y` | Setiri pozýar |
| `Ctrl+Backspace` | Çepdäki sözi pozýar |
| `Ctrl+N` | Setir goşýar |
| `F7`, `Ctrl+F7` | [Gözlemek we çalyşmak](#gözlemek-we-çalyşmak) |
| `Alt+G` | [Setire geçmek](#setire-geçmek) |
| `Alt+PgUp` | Öň düzedilen faýllaryň sanawyny görkezýär |

## Faýl açmak

| Düwme ýa-da element | Näme açýar |
|---|---|
| `F4` | Kursoryň astyndaky faýly |
| `Alt+F4`, `Ctrl+K`, *Faýl > Düzet > Başga redaktor bilen* | Kursoryň astyndaky faýly beýleki redaktorda: aşakda seret |
| `Shift+F4`, *Faýl > Düzet > Täze faýly düzetmek* | [Faýl dialogynda](dialogs.md#faýl-saýlamak) atyny ýazan faýlyňyzy. Heniz ýok at ýazanyňyzda faýl ýazylanda döredilýär |
| *Faýl > Düzet > Açmak* | Faýl dialogynda saýlan faýlyňyzy, faýl dolandyryjysy gerek däl. Heniz ýok at ýazanyňyzda faýl ýazylanda döredilýär |
| `Alt+PgUp` | Öň düzedilen faýllaryň sanawyndan bir faýly |

`F4` Navigator-yň redaktoryny, *Başga redaktor bilen* bolsa başga programmany ulanýar: faýl üçin `editors.ini`-iň
görkezýän programmasyny ([faýl baglanyşyklary](user-menu.md#faýl-baglanyşyklary)), ýok bolsa terminalda gurlan
redaktorlaryň, meselem `vim` ýa-da `nano`-nyň sanawyny, saýlanyňyz öz penjiresinde işleýär. Sazlamalaryň
[Ulgam](settings.md#ulgam) sahypasynda *Içki redaktor* belgisi aýrylanda iki düwme ýerlerini çalyşýar: `F4`
`editors.ini`-iň programmasyny, ýok bolsa `$EDITOR`-y işledýär, *Başga redaktor bilen* bolsa Navigator-yň
redaktoryny ulanýar. `Ctrl+K` şonuň üçin bar: köp penjire dolandyryjylary `Alt+F4` basylanda terminaly ýapýar.

Katalogda `F4` onuň [faýl atributlaryny](file-operations.md#faýl-atributlary) açýar.

Öň düzedilen faýl, galdyran ýeriňizde açylýar.

## Bloklar we bufer

Blok bellemek üçin kursory süýşürýän wagtyňyz `Shift` basyp duruň ýa-da syçan bilen süýräň.

| Düwme | Näme edýär |
|---|---|
| `Ctrl+Ins`, `Ctrl+C` | Bloky göçürýär |
| `Shift+Del`, `Ctrl+X` | Bloky keser |
| `Shift+Ins`, `Ctrl+V` | Goýýar |
| `Ctrl+Del` | Bloky pozýar |
| `Alt+Shift+I`, `Alt+Shift+O` | Bloky çepden ýerleşdirýär we yzyna çekýär |
| `Alt+Shift+U`, `Alt+Shift+L` | Bloky baş harplara, setir harplara öwürýär |
| `Alt+T` | Blogyň setirlerini tertipleýär |
| `Alt+H` | Bloky gizleýär ýa-da görkezýär |

[Göçürmek we goýmak](clipboard.md) sahypasy göçürmek we goýmak düwmeleriniň haýsy terminalda işleýändigini düşündirýär.

*Parametrler* submenýusy şu penjiräniň özüni üýtgedýär, meselem awtomatik çekmäni, setir belgilerini we sintaksis
bölmegini. Täze redaktoryň nämeden başlaýandygy sazlamalaryň [Redaktor/Görüji](settings.md#redaktorgörüji) sahypasynda
bellenýär.

## Gözlemek we çalyşmak

`F7` teksti gözleýär, `Ctrl+F7` bolsa çalyşýar. `Shift+F7` soňky gözlegi gaýtalaýar, çalşygy hem goşmak bilen.

Dialog siziň näme gözleýändigiňize bir çaklama bilen açylýar: bellenen tekst bir setirde bolsa şol, ýogsam kursoryň
astyndaky söz.

![Redaktoryň Çalyşmak dialogy: gözlenýän tekst, täze tekst, parametrler, ugur, gerim we başlangyç](shots/editor-replace.svg)

- *Gözlenýän* gözlenýän tekstdir. Setirde `Down` öňki gözlegleriň taryhyny açýar.
- *Täze tekst*, çalşanda, onuň ýerine goýuljak tekstdir.

### Parametrler

- *Registre duýgur* baş harplary setir harplardan tapawutlandyrýar.
- *Diňe doly sözler* uzyn sözüň bir bölegi bolan ýeri geçýär.
- *Çalşanda soramak* her çalşykdan öň soraýar: *Hawa*, *Ýok*, *Hemmesi* (şuny we soňkularyň hemmesini) ýa-da *Bes et*.

### Nirede gözlemeli

- *Ugur*: tekstiň soňuna tarap *Öňe* ýa-da başyna tarap *Yza*.
- *Gerim*: *Umumy* tekstiň hemmesini, *Saýlanan tekst* diňe bellenen bloky gözleýär.
- *Başlangyç*: *Başyndan* gerimiň başyndan, *Kursordan* kursordan başlaýar.

### Çalyşmak

*OK* ilkinji tapylanyny çalyşýar. *Hemmesini çalyş* hemmesini çalyşýar we näçesiniň çalşylandygyny aýdýar. Her çalşygy
aýratyn yzyna alyp bolýar.

### Gözleg zolagy

`Ctrl+F` we `Ctrl+R` dialog ýerine redaktor penjiresiniň içinde zolak açýar. Ol ýazýan wagtyňyz gözleýär, ekrandaky
her tapylany ýagtyldýar we regulýar aňlatma bilen gözläp bilýär.

## Setire geçmek

![Setire geçmek dialogy, setirinde soňky ýazylan san, 120](shots/go-to-line.svg)

`Alt+G` setir sanyny soraýar we kursory şol setire goýýar. Setirler 1-den sanalýar. Dialog soňky ýazan sanyňyz bilen
açylýar.

## Gyralar

![Formatlaýyş gyralary dialogy: çep gyra 0, sag gyra 72 we abzas çekmesi 4](shots/margins.svg)

*Redaktor > Abzas > Gyralar* abzasy formatlamagyň işleýän üç sanyny belleýär. Olar diňe şu redaktor penjiresine degişlidir;
başlangyç bahalar redaktor sazlamalaryndan alynýar.

- *Çep gyra* her setiriň başlanýan sütünidir.
- *Sag gyra* setiriň ýetip biläýjek iň soňky sütünidir.
- *Abzas* abzasyň birinji setiriniň başlanýan sütünidir.

Abzasy formatlamak üçin ony blok edip belläň we deňleşdirmek üçin `Alt+J`, çep gyra ýanaşdyrmak üçin `Alt+L`, sag gyra
`Alt+R` ýa-da ortalamak üçin `Alt+C` basyň. Bütin blok bir abzas hökmünde garalýar.

## Sintaksis bölmegi

Redaktor we görüji programma, web sahypasy, konfigurasiýa faýly we beýleki köp zadyň tekstini her bölegiň näme
bolýandygyna görä reňkleýär. Faýlyň haýsy reňklemäni alýandygy onuň ady bilen `highlight.ini`-de, belli giňeldişi bolmadyk
skript üçin bolsa onuň birinji setiri, meselem `#!/bin/sh`, bilen kesgitlenýär: *Parametrler > Bölmek faýlyny düzetmek*
şol faýly redaktorda açýar.

```ini
[*.conf]
lexer = ini

[*.txt]
lexer = none
autowrap = on
right_margin = 72
```

- Her bölüm bir [faýl maskasydyr](panels.md#faýl-maskalary). Faýla gabat gelýän we `lexer` görkezýän ilkinji bölüm dili
  saýlaýar; bölümiň almadyk faýlyny Pygments çaklaýar.
- `lexer` dili Pygments-iň atlandyryşy bilen görkezýär (`python3 -m pygments -L lexers` olary sanaýar). `none` hiç zady
  reňklemeýär; `auto` Pygments-e atdan we mazmundan çaklamaga mümkinçilik berýär.
- Bölüm şol faýllar üçin redaktoryň parametrlerini hem bellemegi mümkin, olaryň `navigator.ini`-iň `[editor]`
  bölümindäki atlary bilen: `auto_indent`, `insert_tabs`, `line_numbers`, `soft_wrap`, `autowrap`, `right_margin`,
  `line_ending` we başgalar. Her biri ony belleýän ilkinji gabat gelýän bölümden alynýar. Faýlyň öz bellikleri
  olaryň hemmesini sanaýar. Öň düzedilen faýl, galdyrylan parametrlerini saklaýar.

Bir penjire üçin *Redaktor > Faýlyň görnüşi* (`Ctrl+Shift+H`) başga dil saýlaýar, *Redaktor > Parametrler > Sintaksisi
bölmek* bolsa reňklemäni öçürýär we açýar. Reňkler temanyňkydyr.
