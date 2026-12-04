# Ang editor

Binubuksan ng `F4` sa editor ang file na nasa ilalim ng cursor. Nasa menu na *Editor* din ang bawat utos, na nasa
menu bar habang may bukas na editor.

![Ang editor sa isang Python file: may kulay ang teksto, at ang linya, column, dulo ng linya at encoding ay nasa ibabang frame](shots/editor.svg)

## Mga key

| Key | Ano ang ginagawa nito |
|---|---|
| `F2` | I-save |
| `Shift+F2` | I-save sa ibang pangalan |
| `Ctrl+F4` | Isara ang editor; magtatanong muna ito kung nabago ang teksto |
| `Alt+Backspace` | Undo |
| `Alt+Shift+Backspace` | Redo |
| `Ctrl+Y` | Burahin ang linya |
| `Ctrl+Backspace` | Burahin ang salita sa kaliwa |
| `Ctrl+N` | Maglagay ng linya |
| `F7`, `Ctrl+F7` | [Maghanap at magpalit](#maghanap-at-magpalit) |
| `Alt+G` | [Pumunta sa isang linya](#pumunta-sa-isang-linya) |
| `Alt+PgUp` | Ilista ang mga file na na-edit noon |

## Pagbubukas ng file

| Key o item | Ano ang binubuksan nito |
|---|---|
| `F4` | Ang file na nasa ilalim ng cursor |
| `Alt+F4`, `Ctrl+K`, *File > I-edit > Ibang editor* | Ang file na nasa ilalim ng cursor sa kabilang editor: tingnan sa ibaba |
| `Shift+F4`, *File > I-edit > I-edit ang bagong file* | Isang file na pinangalanan mo sa [file box](dialogs.md#pagpili-ng-file). Ang pangalang wala pa ay gagawin kapag nag-save ka |
| *File > I-edit > Buksan...* | Isang file na pinili mo sa isang file box, nang hindi kailangan ng file manager. Ang pangalang wala pa ay gagawin kapag nag-save ka |
| `Alt+PgUp` | Isang file mula sa listahan ng mga file na na-edit noon |

Ginagamit ng `F4` ang editor ng Navigator, at ng *Ibang editor* ang isa pang programa: ang pinangalanan ng `editors.ini`
para sa file ([mga file association](user-menu.md#mga-file-association)), kung hindi ay isang listahan ng mga editor na
naka-install sa terminal, tulad ng `vim` o `nano`, kung saan ang pipiliin mo ay tatakbo sa sarili nitong window. Kapag
hindi naka-tick ang *Internal na editor* sa pahinang [System](settings.md#sistema) ng mga setting, nagpapalitan ang
dalawang key: ang `F4` ay nagpapatakbo ng programa ng `editors.ini`, kung hindi ay ng `$EDITOR`, at ang *Ibang editor*
ay gumagamit ng editor ng Navigator. Narito ang `Ctrl+K` dahil maraming window manager ang nagsasara ng terminal sa
`Alt+F4`.

Ang `F4` sa isang direktoryo ay nagbubukas ng [mga attribute ng file](file-operations.md#mga-attribute-ng-file) nito.

Ang file na na-edit noon ay bumubukas kung saan mo ito iniwan.

## Mga block at ang clipboard

Pindutin nang matagal ang `Shift` habang ginagalaw ang cursor, o mag-drag gamit ang mouse, para magmarka ng block.

| Key | Ano ang ginagawa nito |
|---|---|
| `Ctrl+Ins`, `Ctrl+C` | Kopyahin ang block |
| `Shift+Del`, `Ctrl+X` | I-cut ang block |
| `Shift+Ins`, `Ctrl+V` | I-paste |
| `Ctrl+Del` | Burahin ang block |
| `Alt+Shift+I`, `Alt+Shift+O` | I-indent at i-unindent ang block |
| `Alt+Shift+U`, `Alt+Shift+L` | Gawing upper case, lower case ang block |
| `Alt+T` | I-sort ang mga linya ng block |
| `Alt+H` | Itago o ipakita ang block |

Ipinapaliwanag ng [Pagkopya at pag-paste](clipboard.md) kung alin sa mga key ng pagkopya at pag-paste ang gumagana sa
aling terminal.

Ang submenu na *Mga opsyon* ang nagpapalit ng gawi ng window na ito, tulad ng awtomatikong pag-indent, mga numero ng linya
at syntax highlighting. Ang sinisimulan ng bagong editor ay itinatakda sa pahinang [Editor/Viewer](settings.md#editorviewer)
ng mga setting.

## Maghanap at magpalit

Ang `F7` ay naghahanap ng teksto at ang `Ctrl+F7` ay nagpapalit nito. Inuulit ng `Shift+F7` ang huling paghahanap, pati
ang pagpapalit.

Bumubukas ang box na may hula sa hinahanap mo: ang markadong teksto kung nasa iisang linya ito, kung hindi ay ang salitang
nasa ilalim ng cursor.

![Ang Replace box ng editor: ang tekstong hahanapin, ang bagong teksto, mga opsyon, direksyon, saklaw at pinagmulan](shots/editor-replace.svg)

- Ang *Hahanapin* ay ang tekstong hahanapin. Ang `Down` sa linya ay nagbubukas ng kasaysayan ng mga naunang paghahanap.
- Ang *Pamalit*, kapag nagpapalit, ay ang ilalagay sa lugar nito.

### Mga opsyon

- Ang *Case sensitive* ay nagtatangi ng malalaking titik sa maliliit.
- Ang *Buong salita lamang* ay nilalaktawan ang tugmang bahagi ng mas mahabang salita.
- Ang *Magtanong bago palitan* ay nagtatanong bago ang bawat pagpapalit: *Oo*, *Hindi*, *Lahat* para sa isang ito at sa
  bawat susunod, o *Kansela*.

### Saan maghahanap

- *Direksyon*: *Paunahan* patungo sa dulo ng teksto, o *Pabalik* patungo sa simula nito.
- *Saklaw*: ang *Global* ay naghahanap sa buong teksto, ang *Napiling teksto* ay sa markadong block lamang.
- *Pinagmulan*: ang *Buong saklaw* ay nagsisimula sa simula ng saklaw, ang *Mula sa cursor* ay sa cursor.

### Pagpapalit

Pinapalitan ng *OK* ang unang tugma. Pinapalitan ng *Palitan lahat* ang bawat isa, at sinasabi kung ilan ang napalitan.
Maaaring i-undo ang bawat pagpapalit nang isa-isa.

### Ang find bar

Ang `Ctrl+F` at `Ctrl+R` ay nagbubukas ng bar sa loob ng window ng editor sa halip na box. Naghahanap ito habang
nagta-type ka, pinapailaw ang bawat tugma sa screen, at maaaring maghanap gamit ang regular expression.

## Pumunta sa isang linya

![Ang Pumunta sa Linya box na may 120, ang numerong huling na-type, sa linya nito](shots/go-to-line.svg)

Humihingi ang `Alt+G` ng numero ng linya at inilalagay ang cursor sa linyang iyon. Binibilang ang mga linya mula 1.
Bumubukas ang box na may numerong huli mong na-type.

## Mga margin

![Ang Mga Margin ng Format box: kaliwang margin 0, kanang margin 72 at indent ng talata 4](shots/margins.svg)

Itinatakda ng *Editor > Talata > Mga margin* ang tatlong numerong pinagtatrabahuhan ng pag-format ng talata. Para lamang
ito sa window ng editor na ito; ang mga panimulang halaga ay mula sa setup ng editor.

- Ang *Kaliwang margin* ay ang column na pinagsisimulan ng bawat linya.
- Ang *Kanang margin* ay ang huling column na maaabot ng isang linya.
- Ang *Talata* ay ang column na pinagsisimulan ng unang linya ng isang talata.

Para mag-format ng talata, markahan ito bilang block at pindutin ang `Alt+J` para i-justify ito, `Alt+L` para ihanay ito
sa kaliwang margin, `Alt+R` sa kanang margin, o `Alt+C` para i-center ito. Ituturing na isang talata ang buong block.

## Syntax highlighting

Kinukulayan ng editor at ng viewer ang teksto ng isang programa, web page, configuration file at marami pang iba ayon sa
kung ano ang bawat bahagi. Ang kulay na makukuha ng isang file ay pinagpapasyahan ng pangalan nito, sa `highlight.ini`, at
para sa script na walang kilalang hulapi, ng unang linya nito, tulad ng `#!/bin/sh`: ang *Mga opsyon > I-edit ang highlight
file* ay nagbubukas ng file na iyon sa editor.

```ini
[*.conf]
lexer = ini

[*.txt]
lexer = none
autowrap = on
right_margin = 72
```

- Ang bawat seksyon ay isang [file mask](panels.md#mga-mask-ng-file). Ang unang seksyong tumutugma sa file at nagpapangalan ng
  `lexer` ang pipili ng wika; ang file na walang kinukuhang seksyon ay hahayaan sa Pygments na manghula.
- Pinangangalanan ng `lexer` ang wika, ayon sa pagpapangalan ng Pygments (inililista sila ng `python3 -m pygments -L lexers`).
  Ang `none` ay walang kinukulayan; hinahayaan ng `auto` ang Pygments na manghula mula sa pangalan at nilalaman.
- Maaari ding itakda ng isang seksyon ang mga opsyon ng editor para sa mga file na iyon, sa mga pangalang taglay nila sa
  seksyong `[editor]` ng `navigator.ini`: `auto_indent`, `insert_tabs`, `line_numbers`, `soft_wrap`, `autowrap`,
  `right_margin`, `line_ending` at iba pa. Bawat isa ay nagmumula sa unang tumutugmang seksyong nagtatakda nito. Inilista
  silang lahat ng mga komento ng file mismo. Ang file na na-edit noon ay nananatili sa mga opsyong iniwan dito.

Para sa isang window, ang *Editor > Uri ng file* (`Ctrl+Shift+H`) ay pumipili ng ibang wika, at ang *Editor > Mga opsyon >
I-highlight ang syntax* ay nag-o-off at nag-o-on ng pagkukulay. Ang mga kulay ay sa tema.

## Hating silip

Ipinapakita ng *Editor > Mga opsyon > Hating silip* (`Ctrl+Shift+P`, o `‖` sa ibabang frame) ang isang Markdown o HTML
file na na-render sa kanan ng teksto nito, gaya ng ipinapakita ng [markup view](viewer.md#ang-espesyal-na-ipinapakita) ng `F3`,
at pinapanatili itong napapanahon sa tina-type mo. Sumusunod ang na-render na bahagi sa teksto: ang itaas nito ay ang
bahaging kinaroroonan ng unang linya ng teksto sa screen. I-drag ang linya sa pagitan ng dalawa para lumapad ang alinmang
panig; ang double click ay hahatiin silang muli nang pantay. Naka-grey ang item para sa ibang mga file. Bumubukas muli
ang file na may hati gaya ng iniwan mo.

![Ang editor sa isang Markdown file: ang teksto sa kaliwa, ang parehong mga tala na na-render sa kanan](shots/editor-preview.svg)

## Mga language server

Ang language server ay isang programang nakakaintindi ng isang wika -- Python, C, Rust, Go, TypeScript at iba pa -- at
nagsasabi kung ano ang mali sa isang teksto habang isinusulat ito. Kapag naka-on ang *Editor > Mga opsyon > Language
server*, binubuksan ng editor ang teksto sa server para sa uri ng file nito, ipinapadala rito ang tina-type mo, at
nilalagyan ng salungguhit ang iniuulat ng server. Kapag naka-on ang *Mga numero ng linya*, ipinapakita ng marka sa tabi
ng numero ang linya: isang error, babala, o tala.

Alam din ng server ang mga pangalan sa teksto: kung saan tinukoy ang bawat isa, saan ito ginagamit, at ano ito.

| Key | Ano ang ginagawa nito |
|---|---|
| `Alt+Down` | Pumunta sa susunod na problema, paikot hanggang sa una; lumalabas ang mensahe nito habang dumaraan |
| `Alt+Up` | Pumunta sa nauna |
| `F12` | Pumunta sa kung saan tinukoy ang pangalang nasa cursor, at buksan ang file nito kung ibang file -- sa isang proyekto, sa tab ng window ng proyekto; maraming lugar ang iaalok sa isang box |
| `Shift+F12` | Bawat lugar na ginagamit ang pangalang nasa cursor, sa isang box; pumili ng isa para pumunta rito |
| `Ctrl+Alt+Left` | Bumalik sa pinagmulan ng huling `F12` o reference; ulitin para sa nauna pa |
| `Ctrl+Shift+I` | Ang sinasabi ng server tungkol sa pangalang nasa cursor -- ang uri nito, ang dokumentasyon nito -- sa tabi nito, hanggang sa susunod na key |
| `Ctrl+Space` | Ang mga pangalang maaaring ilagay sa cursor, sa isang box sa ilalim nito; ang pagta-type ay nagpapaliit ng listahan, inilalagay ng `Enter` ang napili sa halip na ang pangalang sinimulan. Ang kaisa-isa ay direktang ipinapasok |
| `Ctrl+Shift+Space` | Ang tawag na kinaroroonan ng cursor: ang mga parameter nito, na nakahiwalay ang tina-type |
| `Ctrl+Alt+L` | I-ayos ang teksto gaya ng ginagawa ng server: mga indent, mga blangko, mga putol ng linya. Kapag may markadong block, ang mga linya lamang nito, kung kaya ng server |
| `Shift+F6` | Palitan ang pangalan ng pangalang nasa cursor: hihingin ang bagong pangalan, saka babaguhin saanman ito ginagamit |
| `Alt+Enter` | Ang iniaalok ng server na gawin dito -- ayusin ang problemang nasa cursor, ayusin ang mga import -- sa isang box; pumili ng isa para gawin ito |

Ang binabago ng mga ito ay binabago sa editor, hindi kailanman direkta sa disk: ang file na naaabot ng pagbabago at hindi
bukas ay bubuksan sa sarili nitong window, nabago ang teksto at hindi na-save, para matingnan at ma-save mo ito -- o ma-undo
doon, isang hakbang bawat file. Ang completion na nangangailangan ng import ay dala rin ito, sa parehong hakbang ng undo.

Ang ilan ay kusang dumarating habang nagta-type ka: pagkatapos ng `.` bumubukas ang box ng mga pangalan, at pagkatapos ng
`(` lumalabas ang mga parameter ng tawag sa tabi ng cursor at sumusunod sa iyo mula isa hanggang sa susunod habang
nagta-type ka ng mga kuwit -- ang server ang pumipili kung aling mga character ang gumagawa nito.

Lahat ng ito ay nasa *Editor > Language server* at, sa right click sa teksto, sa *Mga tool ng language server*, kasama ang
*Mga problema...* (`Ctrl+Alt+P`), na naglilista ng bawat problema sa isang box na mapipili. Ang pagpapahinga ng mouse sa
salitang may salungguhit ay nagpapakita rin ng mensahe nito. Ang `Ctrl+Shift+I` at `Ctrl+Shift+Space` ay umaabot lamang
sa Navigator sa terminal na gumagamit ng kitty keyboard protocol; sa iba, gamitin ang menu.

Naka-off ang opsyon para sa bagong editor; ang *Language server* sa *Mga opsyon > Configuration > Editor/Viewer* ay nag-o-on
nito para sa bawat isa. Kung aling server ang tatakbo para sa aling file ay nasa `lsp.ini`, sa tabi ng `navigator.ini`,
na binubuksan ng *Mga opsyon > I-edit ang language servers file*:

```ini
[*.py;*.pyi]
command = pylsp
language = python
roots = pyproject.toml;setup.py;.git
```

- Ang bawat seksyon ay isang [file mask](panels.md#mga-mask-ng-file); ang unang tumutugma sa file ang pumipili ng server.
- Ang `command` ay ang command line ng server. Ang walang laman, o `none`, ay nangangahulugang walang server para sa mga
  file na iyon.
- Ang `language` ay ang pangalan ng wika ayon sa pagkakakilala ng mga server.
- Pinangangalanan ng `roots` ang mga file o folder na nagmamarka ng pinakaitaas na folder ng isang proyekto, hinahanap mula
  sa folder ng file pataas. Isang beses sinisimulan ang server para sa bawat proyekto at ibinabahagi ng bawat file dito,
  at inihihinto isang minuto matapos maisara ang huling file nito.

Inililista ng file ang mga karaniwang server: `pylsp`, `clangd`, `rust-analyzer`, `gopls`, `typescript-language-server`,
`bash-language-server`, `lua-language-server` at `jdtls`. Hindi sila bahagi ng Navigator: i-install ang mga gusto mo.
Ang hindi naka-install ay sinasabi nang isang beses, kapag unang humiling ang isang file nito. Mga file lamang sa disk ang
binubuksan sa server; ang file sa remote drive o sa archive ay ine-edit gaya ng dati.

## Mga proyekto

![Isang proyekto: ang puno ng folder nito sa kaliwa, dalawang file sa mga tab, at ang teksto ng pangalawa](shots/project.svg)

Pumipili ang *File > Mga proyekto > Buksan...* ng folder mula sa isang [puno](trees.md#palitan-ang-direktoryo) at binubuksan ito
bilang proyekto: isang window ng editor na may mga file ng folder sa isang puno sa kaliwa at isang tab para sa bawat
bukas na file sa itaas ng teksto. Ang folder ay maaaring nasa disk o saanman naaabot ng isang panel, tulad ng SFTP server,
archive o container; ang file mula sa ibang drive ay kinukuha at ibinabalik kapag sine-save mo ito, gaya ng ginagawa ng
`F4` doon.

| Key o mouse | Ano ang ginagawa nito |
|---|---|
| `Enter` o double click sa isang file sa puno | Buksan ito sa isang tab, o iharap ang tab nito |
| `Enter` sa isang direktoryo, `+`, `-` | Buksan o isara ang sanga |
| `Alt+F1` | Lumipat sa pagitan ng puno at teksto |
| `Ctrl+Tab`, `Ctrl+Shift+Tab` | Ang susunod na tab, ang nauna |
| Isang click sa isang tab | Ipakita ang file nito |
| Isang click sa `×` ng isang tab | Isara ito; magtatanong muna kung nabago ang teksto |
| Pag-drag ng isang tab | Ilipat ito sa strip |
| Isang right click sa isang tab | *Isara*, *Isara lahat*, *Isara ang iba* |
| Pag-drag sa linya sa pagitan ng puno at teksto | Palapadin o paliitin ang puno; ibinabalik ito ng double click |
| `Ctrl+R`, `Ctrl+H` sa puno | Basahing muli ang puno; ipakita o itago ang mga dot-file |

Bawat tab ay may sariling cursor, block, mga marker at undo, at ang `F2`, paghahanap at ang menu na *Editor* ay gumagana sa
ipinapakitang tab. Sine-save ng `Ctrl+F2` ang bawat nabagong tab. Ang pagsasara ng window ay magtatanong tungkol sa bawat
nabagong file nang isa-isa.

Inililista ng *File > Mga proyekto > Listahan...* ang mga proyektong binuksan noon, ang pinakabago muna, gaya ng ginagawa ng
listahan ng mga file na na-edit noon (ang `Space` ay nag-pin ng isa, ang `Delete` ay nakakalimot). Bumubukas muli ang
proyekto gaya ng iniwan mo: ang mga tab nito, ang ipinapakita, ang lugar ng bawat file, ang lapad ng puno at ang mga
bukas nitong sanga. Ang huling limang proyektong binuksan ay nakalista rin sa dulo ng menu na *Mga proyekto* mismo, na
may numerong `1` hanggang `5`.
