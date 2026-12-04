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

## Deslapky görnüş ýanynda

*Redaktor > Parametrler > Deslapky görnüş ýanynda* (`Ctrl+Shift+P` ýa-da aşaky çarçuwadaky `‖`) Markdown ýa-da HTML faýlyny
tekstiň sagynda işlenen görnüşde görkezýär, `F3`-iň [markup görnüşiniň](viewer.md#aýratyn-görkezilýän-zatlar) görkezişi
ýaly, we ýazýan zatlaryňyz bilen yzarlaýar. Işlenen tarap tekste eýerýär: onuň ýokarsy tekstiň ekrandaky birinji
setiriniň bar bolan bölegidir. Iki tarapyň aralygyndaky çyzygy süýräp, islendik tarapy giňeldip bolýar; goşa basyş olary
ýene deň bölýär. Beýleki faýllar üçin element elýeterli däl. Faýl, bölünişi galdyran ýeriňiz ýaly gaýtadan açylýar.

![Markdown faýlyndaky redaktor: çepde tekst, sagda şol bellikler işlenen görnüşde](shots/editor-preview.svg)

## Dil serwerleri

Dil serweri, bir dili -- Python, C, Rust, Go, TypeScript we beýlekileri -- düşünýän we tekst ýazylýan wagty onda nämäniň
ýalňyşdygyny aýdýan programmadyr. *Redaktor > Parametrler > Dil serweri* açyk bolsa redaktor teksti faýlynyň görnüşi üçin
serwerde açýar, ýazýanlaryňyzy oňa iberýär we serweriň habar berenini aşagyndan çyzýar. *Setir belgileri* açyk bolsa sanyň
ýanyndaky bellik setiri görkezýär: ýalňyşlyk, duýduryş ýa-da bellik.

Serwer tekstdäki atlary hem bilýär: her biriniň nirede kesgitlenendigini, nirede ulanylýandygyny we nämedigini.

| Düwme | Näme edýär |
|---|---|
| `Alt+Down` | Indiki meselä geçýär, soňundan birinjä aýlanýar; habary geçip barýarka görkezilýär |
| `Alt+Up` | Öňki meselä geçýär |
| `F12` | Kursordaky adyň kesgitlenen ýerine geçýär, başga faýlda bolsa şol faýly açýar -- taslamada taslamanyň penjiresiniň sahypasynda; birnäçe ýer bolsa dialogda hödürlenýär |
| `Shift+F12` | Kursordaky adyň ulanylýan her ýerini dialogda görkezýär; birini saýlaň, şoňa geçersiňiz |
| `Ctrl+Alt+Left` | Soňky `F12` ýa-da salgylanma alnan ýere gaýdýar; ýene bir gezek basyp öňkä gaýdýar |
| `Ctrl+Shift+I` | Kursordaky ad barada serweriň aýdýanlaryny -- onuň görnüşini, resminamasyny -- ýanynda, indiki düwmä çenli görkezýär |
| `Ctrl+Space` | Kursoryň ýerinde bolup biljek atlary onuň aşagyndaky dialogda görkezýär; ýazmak sanawy daraldýar, `Enter` saýlanany başlanan adyň ýerine goýýar. Ýekeje at bolsa, derrew goýulýar |
| `Ctrl+Shift+Space` | Kursoryň içindäki çagyryş: onuň parametrleri, ýazylýany bölünip görkezilýär |
| `Ctrl+Alt+L` | Teksti serweriň edişi ýaly ýerleşdirýär: çekmeler, boşluklar, setir bölünişikleri. Blok bellenen bolsa, serwer edip bilse, diňe onuň setirlerini |
| `Shift+F6` | Kursordaky ady atlandyrýar: täze ady soraýar, soň ulanylýan ýeriniň hemmesinde üýtgedýär |
| `Alt+Enter` | Serweriň şu ýerde etmegi hödürleýän zatlaryny -- kursoryň astyndaky meseläni düzetmek, import-lary tertipleşdirmek -- dialogda görkezýär; birini saýlaň, ol ýerine ýetirilýär |

Bularyň üýtgedýän zady redaktorda üýtgedilýär, hiç haçan göni diskde däl: üýtgeşmäniň degýän, açyk däl faýly öz
penjiresinde açylýar, tekst üýtgedilýär we ýazylman galýar, şonuň üçin oňa seredip ýazyp ýa-da ol ýerde yzyna alyp
bilersiňiz, her faýl üçin bir ädim. Import gerek bolan doldurma ony hem şol bir yzyna alyş ädiminde getirýär.

Käbiri ýazýan wagtyňyz özbaşdak bolýar: `.`-dan soň atlaryň dialogy açylýar, `(`-den soň çagyryşyň parametrleri
kursoryň ýanynda görkezilýär we ýazýan wagtyňyz birinden beýlekisine eýerýär -- haýsy nyşanlaryň muny edýändigi
serweriň saýlawydyr.

Olaryň hemmesi *Redaktor > Dil serweri* menýusynda we tekstde sag basyşda *Dil serweriniň gurallary*-nda bar,
*Meseleler...* (`Ctrl+Alt+P`) bilen bilelikde, ol her meseläni dialogda sanaýar we birini saýlamaga mümkinçilik berýär.
Çyzylan sözüň üstünde syçany saklamak hem onuň habaryny görkezýär. `Ctrl+Shift+I` we `Ctrl+Shift+Space` Navigator-a
diňe kitty keyboard protocol-yny bilýän terminalda ýetýär; başga ýerde menýuny ulanyň.

Täze redaktor üçin parametr öçürilen; *Parametrler > Konfigurasiýa > Redaktor/Görüji* içindäki *Dil serweri* ony
hemmesi üçin açýar. Haýsy faýl üçin haýsy serweriň işleýändigi `navigator.ini`-niň ýanyndaky `lsp.ini`-dir, ony
*Parametrler > Dil serwerleri faýlyny düzetmek* açýar:

```ini
[*.py;*.pyi]
command = pylsp
language = python
roots = pyproject.toml;setup.py;.git
```

- Her bölüm bir [faýl maskasydyr](panels.md#faýl-maskalary); faýla gabat gelýän ilkinji bölüm serweri saýlaýar.
- `command` serweriň buýruk setiridir. Boş ýa-da `none` şol faýllar üçin serweriň ýokdugyny aňladýar.
- `language` serwerleriň bilýän dil adydyr.
- `roots` taslamanyň ýokarky bukjasyny belleýän faýllaryň ýa-da bukjalaryň atlaryny berýär, faýlyň bukjasyndan ýokary
  gözlenýär. Serwer her taslama üçin bir gezek başladylýar we onuň içindäki hemme faýl tarapyndan paýlaşylýar, soňky
  faýly ýapylandan bir minut soň duruzylýar.

Faýlda adaty serwerler sanalýar: `pylsp`, `clangd`, `rust-analyzer`, `gopls`, `typescript-language-server`,
`bash-language-server`, `lua-language-server` we `jdtls`. Olar Navigator-yň bölegi däl: isleýänleriňizi guruň.
Gurlan däl serweri, faýl ony ilkinji gezek soranda, bir gezek aýdylýar. Diňe diskdäki faýllar serwerde açylýar; uzakdaky
diskdäki ýa-da arhiwdäki faýl öňküsi ýaly düzedilýär.

## Taslamalar

![Taslama: çepde bukjasynyň agajy, sahypalarda iki faýl we ikinjisiniň teksti](shots/project.svg)

*Faýl > Taslamalar > Açmak...* [agaçdan](trees.md#bukjany-çalyşmak) bukja saýlaýar we ony taslama hökmünde açýar: çepde
bukjanyň faýllary agaçda, tekstiň ýokarsynda bolsa her açyk faýl üçin sahypa bolan redaktor penjiresi. Bukja diskde ýa-da
panelleriň ýetýän islendik ýerinde, meselem SFTP serwerinde, arhiwde ýa-da konteýnerde bolup biler; başga diskdäki faýl
getirilýär we ony ýazanyňyzda yzyna goýulýar, `F4`-iň şol ýerde edişi ýaly.

| Düwme ýa-da syçan | Näme edýär |
|---|---|
| Agaçdaky faýlda `Enter` ýa-da goşa basyş | Ony sahypada açýar ýa-da sahypasyny öňe getirýär |
| Katalogda `Enter`, `+`, `-` | Şahany açýar ýa-da ýapýar |
| `Alt+F1` | Agaç bilen tekstiň arasynda geçýär |
| `Ctrl+Tab`, `Ctrl+Shift+Tab` | Indiki sahypa, öňki sahypa |
| Sahypada basyş | Onuň faýlyny görkezýär |
| Sahypanyň `×` düwmesinde basyş | Ony ýapýar; tekst üýtgedilen bolsa öňürti soraýar |
| Sahypany süýrmek | Ony zolakda süýşürýär |
| Sahypada sag basyş | *Ýapmak*, *Hemmesini ýapmak*, *Beýlekilerini ýapmak* |
| Agaç bilen tekstiň arasyndaky çyzygy süýrmek | Agajy giňeldýär ýa-da daraldýar; goşa basyş ony yzyna goýýar |
| Agaçda `Ctrl+R`, `Ctrl+H` | Agajy gaýtadan okaýar; nokat bilen başlaýan faýllary görkezýär ýa-da gizleýär |

Her sahypa öz kursoryny, blogyny, belgilerini we yzyna alyşyny saklaýar, `F2`, gözleg we *Redaktor* menýusy görkezilen
sahypa işleýär. `Ctrl+F2` her üýtgedilen sahypany ýazýar. Penjiräni ýapmak her üýtgedilen faýl barada yzly-yzyna soraýar.

*Faýl > Taslamalar > Sanaw...* öň açylan taslamalary täzeden köne tertipde sanaýar, öň düzedilen faýllaryň sanawynyň
edişi ýaly (`Space` birini berkidýär, `Delete` ony unudýar). Taslama galdyran ýeriňiz ýaly gaýtadan açylýar: onuň
sahypalary, görkezilýäni, her faýlyň ýeri, agajyň ini we açyk şahalary. Iň soňky bäş açylan taslama *Taslamalar*
menýusynyň özüniň ahyrynda hem `1`-den `5`-e çenli belgilenip sanalýar.
