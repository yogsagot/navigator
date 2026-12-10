# Ang viewer

Ipinapakita ng `F3` ang file sa ilalim ng cursor nang hindi ito binabago. Agad itong bumubukas gaano man kalaki ang file.

![Ang viewer sa isang Python file, may kulay ang teksto, at ang puwesto sa file ay nasa ibabang frame](shots/viewer.svg)

## Mga key

| Key | Ano ang ginagawa nito |
|---|---|
| `Up`, `Down`, `PgUp`, `PgDn` | Mag-scroll |
| `F2` | I-wrap ang mahahabang linya, o itigil ang pag-wrap |
| `F4` | Magpalit sa pagitan ng text, hex at dump |
| `F5` | Pumunta sa isang address |
| `F6` | Palitan ang character filter |
| `F7` | Maghanap; ang `Shift+F7` ay naghahanap muli, ang `Ctrl+F7` pabalik |
| `Shift+F3` | Ipakita ang Markdown, HTML o katulad na file nang naka-render, o bilang source nito |
| `Shift+F4` | I-edit ang file |
| `Shift+F5` | I-save ang file sa ibang pangalan |
| `Shift+F6` | Piliin ang encoding na ginagamit sa pagbasa ng teksto |
| `Ctrl+T` | Sundan ang dulo ng file na patuloy na lumalaki |
| `Ctrl+G` | Ipakita lamang ang mga linyang tumutugma sa isang teksto |
| `Alt+PgDn` | Ilista ang mga file na tiningnan dati |
| `Esc`, `F3` | Isara ang viewer |

![Ang parehong file sa hex mode: ang offset, ang mga byte at ang mga karakter na kinakatawan nila](shots/viewer-hex.svg)

Nasa menu na *Tingnan* din ang mga parehong utos, na nasa menu bar habang bukas ang isang viewer.

Sa hex mode, maaari mong baguhin ang mga byte: mag-type ng mga hex digit sa ibabaw nila, o pindutin ang `Tab` at
mag-type ng mga karakter. Isinusulat ng `Shift+F2` ang mga pagbabago sa file.

## Pagbubukas ng file

| Key o item | Ano ang ginagawa nito |
|---|---|
| `F3`, *File > Tingnan > Gaya ng dati* | Tinitingnan ang file sa ilalim ng cursor sa paraang pinakamainam para sa uri nito, sa ibaba |
| `Alt+F3`, *File > Tingnan > Ibang viewer* | Tinitingnan ito sa viewer ng Navigator, hindi kailanman bilang talahanayan, archive o gamit ang programa ng `viewers.ini` |
| *File > Tingnan > Bilang Teksto*, *Bilang Hex* | Binubuksan ang viewer sa text o hex mode |
| *File > Tingnan > Bilang DataBase* | Binubuksan ang dBase o SQLite file bilang [talahanayan](#mga-talahanayan), anuman ang pangalan nito |
| *File > Tingnan > Bilang Spreadsheet* | Binubuksan ang CSV o TSV file bilang talahanayan |
| *File > Tingnan > Buksan* | Tinitingnan ang file na pipiliin mo sa [kahon ng file](dialogs.md#pagpili-ng-file), nang hindi kailangan ng file manager |
| `Alt+PgDn` | Tinitingnan ang file mula sa listahan ng mga file na tiningnan dati |

Binubuksan ng `F3` ang dBase, SQLite o CSV file bilang talahanayan at pumapasok sa loob ng archive, gaya ng `Enter`. Kung hindi,
kapag may programang itinakda ang `viewers.ini` para sa file, ang programang iyon ang nagpapakita nito ([mga file association](user-menu.md#mga-file-association));
kung wala, ang viewer ng Navigator. Kapag hindi minarkahan ang *Internal na viewer* sa pahinang [Sistema](settings.md#sistema) ng
mga setting, pinapatakbo ng `F3` ang programa ng `viewers.ini`, kung wala ay ang `$PAGER`.

Binibilang ng `F3` sa isang direktoryo ang laki ng lahat ng nasa loob nito.

## Ang espesyal na ipinapakita

Ang ilang file ay ipinapakita bilang ibang bagay at hindi bilang teksto nila. Ang `Shift+F3`, o *Tingnan > Tanaw na markup*, ay
nagpapalit sa pagitan nito at ng sariling teksto ng file; ang marka sa ibabang frame, gaya ng `{Markdown}`, ay may guhit
habang teksto ang nakikita mo, at ang pag-click dito ay nagpapalit din.

![Isang Markdown file na ipinapakita bilang pahina: may salungguhit na heading, isang talata, isang listahang may bullet at isang talahanayan, at {Markdown} sa ibabang frame](shots/markup-view.svg)

- **Markdown at HTML** ay ipinapakita bilang pahina: nakalatag ang mga heading, listahan, talahanayan, sipi at
  code block, at ang mga talata ay inaayos ayon sa lapad ng window. Maaaring magbukas ng link sa pahina ang iyong terminal.
  Ang paghahanap gamit ang `F7` ay naghahanap sa teksto ng mismong file at ipinapakita ang lugar sa pahina.
- Kapag may [plugin](plugins.md) na *documents*, ipinapakita rin bilang pahina ang **mga file na reStructuredText, EPUB, Word at
  OpenDocument**, at **ang PDF** bilang teksto nito, pahina por pahina: hindi isinasama ang mga larawan dito, at hindi
  nahahanap ng `F7` ang teksto ng PDF, dahil nakabalot ito sa loob ng file.
- **Ang sining ANSI** (`.ans`) ay ipinipinta sa sarili nitong mga kulay, gaya ng pagguhit dito ng isang DOS screen o
  BBS: ang mga block at linya nito ng code page 437, ang labing-anim nitong kulay ng VGA, at ang mga galaw ng cursor
  nito. Ipinapakita ng `Shift+F3` ang mga escape code nito sa halip.
- **Ang larawan** ay iginuguhit bilang larawan sa terminal na kayang gumuhit nito, sa pamamagitan ng graphics protocol ng kitty o
  sixel. Karamihan ng uri ng larawan ay nangangailangan ng Python package na Pillow (`pip install navigator-fm[images]`);
  kung wala ito, PNG lamang sa kitty ang iginuguhit. Sa iba, ipinapakita ang mga byte ng larawan. Ang `--graphics` sa
  [command line](command-line.md#mga-kulay-at-karakter) ang nagsasabi kung ano ang kaya ng terminal kapag pumalya ang pagtatanong dito.
- **JSON, YAML, TOML, XML at property list** ay bumubukas bilang teksto, at ipinapakita ang mga ito ng `Shift+F3` bilang [puno ng
  data](#ang-puno-ng-data).
- **Ang mga dBase, SQLite at CSV file** ay bumubukas bilang [talahanayan](#mga-talahanayan) ng mga tala sa sarili nilang window.

Ang file na higit sa 4 MB, o ang larawang higit sa 64 MB, ay ipinapakita bilang teksto nito. Sinasabi ng mga setting na
[Uri ng viewer](settings.md#uri-ng-viewer) kung aling mga uri ang espesyal na ipinapakita, at sa aling mga file mask.

## Mabilis na silip

Ipinapakita ng `Ctrl+Q` ang file sa ilalim ng cursor sa lugar ng kabilang panel, at sinusundan ang cursor habang gumagalaw ito. Inililipat
ng `Tab` ang keyboard sa loob ng view, kung saan gumagana ang mga key ng viewer.

![Mabilis na silip sa lugar ng kanang panel: ang teksto ng file na LICENSE sa ilalim ng cursor ng kaliwang panel](shots/quick-view.svg)

## Paghahanap

Hinahanap ng `F7` ang file. Ang `Shift+F7` ay naghahanap muli at ang `Ctrl+F7` ay naghahanap pabalik.

![Ang kahon ng Hanapin ng viewer: ang teksto, ang parehong teksto bilang hex byte, mga opsyon at ang direksyon](shots/viewer-find.svg)

- Ang *Hanapin* ay ang tekstong hahanapin. Ang *Hex* ay ang parehong paghahanap na isinulat bilang mga byte sa hex digit; mag-type sa
  alinmang linyang akma sa hinahanap mo.
- Ang *Case sensitive* ay nagkakaiba sa malalaki at maliliit na titik.
- Ang *Buong salita* ay lumalampas sa tekstong bahagi ng mas mahabang salita.
- *Direksyon*: *Forward* patungo sa dulo ng file, o *Pabalik* patungo sa simula nito.

Ipinapakita ang progreso ng paghahanap sa malaking file, at tinatapos ito ng *Ihinto*, `Esc` o `Enter`.

## Pagpunta sa isang address

Sa hex mode, humihingi ang `F5` ng *Address*, isang puwesto sa file na isinulat sa hex, at ipinapakita ang file mula roon.

## Pag-filter ng mga linya

Ipinapakita ng `Ctrl+G`, o *Tingnan > I-filter ang mga linya*, ang mga linyang naglalaman lamang ng isang teksto.

![Ang kahon ng I-filter ang mga linya: ang tekstong error, at ang mga opsyong Regular expression, Case sensitive at Baligtarin](shots/filter-lines.svg)

- Ang *Regular expression* ay itinuturing ang teksto bilang regular expression.
- Ang *Case sensitive* ay nagkakaiba sa malalaki at maliliit na titik.
- Ang *Baligtarin (hindi tumutugma)* ay nagpapakita ng mga linyang hindi naglalaman nito.

## Ang puno ng data

Ang `Shift+F3` sa JSON, YAML, TOML, XML o property-list file ay nagpapakita ng data nito bilang puno, at ang `Shift+F3` muli ay
bumabalik sa teksto. Ang hilera sa ibaba ay ang path ng node sa ilalim ng cursor.

![Ang puno ng data ng isang JSON file: ang mga key at value nito, bukas ang mga sangang panels at servers, at .panels, ang path ng node sa ilalim ng cursor, sa ibaba](shots/data-tree.svg)

| Key | Ano ang ginagawa nito |
|---|---|
| `F7` | Hanapin ang mga key at value; ang `Shift+F7` ay naghahanap muli |
| `Ctrl+S` | Maghanap ng key habang tina-type ito |
| `Ctrl+Ins` | Kopyahin ang path ng node sa clipboard |
| `Ctrl+Shift+C` | Kopyahin ang value ng node sa clipboard |
| `Shift+F4` | I-edit ang file |
| `Esc` | Isara ang window |

Nasa menu na *Data* din ang mga parehong utos, at ang *Buksan lahat*.

## Paghahanap sa talahanayan

Hinahanap ng `F7` sa talahanayan ang isang teksto sa mga tala. Inuulit ng `Shift+F7` ang paghahanap.

- Ang *Hahanapin* ay ang tekstong hahanapin.
- Ang *Case sensitive* ay nagkakaiba sa malalaki at maliliit na titik.
- *Saklaw*: ang *Sa field ng cursor* ay tumitingin lamang sa column na kinaroroonan ng cursor, ang *Lahat ng field* sa bawat column.
- *Direksyon*: *Forward* mula sa cursor patungo sa huling tala, *Pabalik* patungo sa una, o *Buong saklaw*
  mula sa unang tala.

## Mga talahanayan

Ang dBase, SQLite o CSV file ay bumubukas bilang talahanayan ng mga tala.

![Isang CSV file bilang talahanayan: isang header row na may limang column at walong tala, at 1/8 sa ibabang frame](shots/table-view.svg)

- Ipinapakita ng `F2` ang istruktura ng talahanayan: ang mga field nito at ang mga uri nila.
- Ang `F3` sa memo field ay nagpapakita ng teksto ng memo sa isang kahon, kung saan gumagana ang mga key ng viewer.
- Humihingi ang `F6` sa SQLite file ng isang query. Tanging query na nagbabasa lamang ang pinapatakbo; hindi kailanman binabago ang file.
- Itinatakda ng `Shift+F6` sa CSV o TSV file kung paano ito hinahati sa mga cell: ang *Delimiter* (*Kuwit*, *Tuldok-kuwit*, *Tab*,
  *Pipe*, o *Iba pa* kasama ang karakter na tinype sa tabi nito), kung ang *Header ang unang hilera*, at ang
  *Encoding*.
