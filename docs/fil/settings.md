# Mga setting

Hawak ng *Mga opsyon > Mga Setting* ang bawat setting sa labinlimang pahina. Nagpapalit ng pahina ang `Ctrl+PgUp` at
`Ctrl+PgDn`; binubuksan ng mga item sa *Mga opsyon > Configuration* at *Mga opsyon > File Manager* ang box sa sarili
nitong pahina. Kapag itinigil ang mouse sa isang opsyon, ipinapakita nito kung ano ang ginagawa nito.

Agad na ina-apply ng *OK* ang mga pagbabago at isinusulat ang mga ito sa `navigator.ini`. Itinatapon ng *Kansela* ang
mga ito.

![Ang Settings box sa pahina nitong Mga Kumpirmasyon, kasama ang mga tab ng mga pahina sa itaas](shots/settings.svg)

## Sistema

![Ang Settings box sa pahina nitong Sistema: ang mga opsyon, ang pansamantalang direktoryo, ang gagawin sa di-inaasahang error, ang ulat ng bitin at ang root access](shots/settings-system.svg)

- *Internal na editor* at *Internal na viewer*: ginagamit ng `F4` at `F3` ang sariling editor at viewer ng Navigator.
  Kapag naka-off, pinapatakbo nila ang programang pinangalanan sa `$EDITOR` at `$PAGER`.
- *Gamitin ang system clipboard*: kumopya mula at mag-paste sa clipboard ng desktop. Kapag naka-off, may sariling
  clipboard ang Navigator.
- *Ipakita ang nakatagong file*: ipinapakita ng bagong panel ang mga nakatagong file. Ang `Ctrl+H` ang nagpapalit nito
  para sa isang panel.
- *Mag-sync pagkatapos kumopya*: isinusulat nang buo sa disk ang bawat kinopyang file bago ito ituring na tapos.
- *Internal na terminal*: ipinapakita ng `Ctrl+O` ang console sa loob ng Navigator. Kapag naka-off, ibinibigay nito sa
  shell ang buong terminal.
- *Naka-zoom ang command window* at *Modal ang command window*: kung paano nagbubukas ang command na pinatakbo sa
  sarili nitong window.
- *Pansamantalang dir*: kung saan napupunta ang mga pansamantalang file. Ang walang laman ay nangangahulugang `$TMPDIR`.
- *Di-inaasahang error*: ang di-inaasahang error ay magpapakita ng mensahe na may mga detalye nito, o ihihinto ang
  Navigator at ipi-print ang mga ito.
- *I-report ang bitin sa*: ilang segundong maaaring hindi tumugon ang Navigator bago isulat ang dahilan sa
  `errors.log`.
- *Root access*: kung paano maaaring ulitin bilang root ang hakbang na tinanggihan ng pahintulot: sa pamamagitan ng
  `sudo`, ng `pkexec`, o hindi kailanman.
- *Bukas ang root habang idle*: ilang minutong nananatiling bukas ang root access pagkatapos ng huling paggamit nito.
  Tingnan ang [Pagtatrabaho bilang root](as-root.md).

## Pagsisimula

![Ang Settings box sa pahina nitong Pagsisimula: ang mga opsyon sa pagsisimula at pagsasara](shots/settings-startup.svg)

- *Kusang patakbuhin ang User Menu*: bumubukas ang user menu (`F2`) kapag nagsimula ang Navigator.
- *I-clear ang History*: inaalis sa bawat simula ang mga entry ng history na hindi naka-pin.
- *Lumabas kapag isang oras na idle*: humihinto ang Navigator pagkatapos ng isang oras na walang key o click.
- *Kusang i-save ang Desktop*: sine-save ang mga window kapag lumabas ka at ibinabalik sa susunod na simula.
- *Panatilihin ang direktoryo*: pinananatili ng aktibong panel ang direktoryo nito pagkatapos ng isang command, at sa
  naibalik na desktop.

## Interface

![Ang Settings box sa pahina nitong Interface: ang mga opsyon ng screen, laki ng history at antala ng tip, at ang wika, mga kulay, glyph, marka, direksyon, tab at strip ng window](shots/settings-interface.svg)

- *Orasan*, *Itago ang menu bar*, *Itago ang status line*: ang orasan sa menu bar, ang menu bar mismo hanggang sa
  `F10`, at ang key bar sa ilalim na linya.
- *ESC para sa user screen*: ipinapakita ng `Esc` sa walang lamang command line ang console hanggang sa susunod na key.
- *Itago ang Command Line* at *Kusang itago ang Command Line*: itago ang command line palagi, o habang walang laman
  ito.
- *Block na cursor sa insert*: block na cursor sa command line.
- *Tandaan ang puwesto ng editor* at *Tandaan ang puwesto ng viewer*: muling bumubukas ang file sa window, at sa puwestong
  iniwan nito.
- *Subaybayan ang pag-edit*, *Subaybayan ang pag-view*, *Subaybayan ang direktoryo*: panatilihin ang mga listahang
  ipinapakita ng `Alt+PgUp`, `Alt+PgDn` at `Alt+Backspace`.
- *Laki ng history*: ilang entry ang pinananatili ng bawat listahan ng history.
- *Antala ng tip (ms)*: gaano katagal itinitigil ang mouse bago lumabas ang tooltip; 0 para wala.
- *Wika*: ang wika ng mga caption at mensahe.
- *Mga kulay*: ilang kulay ang ipapadala sa terminal.
- *Mga glyph*: aling mga karakter ang ipinapalagay na meron ang font ng terminal: payak na ASCII, Unicode, o mga icon
  ng Nerd Font.
- *Palabuin sa likod*: pinapalabo ang nasa likod ng dialog.
- *Mga marka*: kung paano iginuguhit ang mga check box at radio button.
- *Daloy ng text*: kaliwa pakanan, kanan pakaliwa, o ayon sa pagbasa ng wika.
- *Tab ng Setting*: kung saan ipinapakita ng box na ito ang mga tab nito.
- *Strip ng window*: kung ililista ang mga bukas na window sa menu bar, ayon sa numero o may mga pamagat.

## Mga Kumpirmasyon

Ang bawat box ay nagpapatanong sa Navigator bago ang aksyon: pagbura ng isang file, pagbura ng ilan, pagbura ng
direktoryong hindi walang laman, pagbura ng mga read-only na file, paggawa ng direktoryong pinangalanan ng isang kopya,
isang drag-and-drop, paglabas, pag-save sa editor, pagbura ng bookmark, at pagsara ng command window na tumatakbo pa
ang command.

## Mga saver

![Ang Settings box sa pahina nitong Mga saver: ang napili at magagamit na mga screen saver, at ang oras bago magsimula ang isa](shots/settings-savers.svg)

Pumapalit ang screen saver sa screen pagkatapos ng panahong walang key o click.

- Salitan ang mga *Napili*. Naglilipat ng isa mula sa *Magagamit* ang *Idagdag*, at inaalis ito ng *Alisin*.
- Ang *Oras* ay gaano katagal maghihintay, o *Wala*.
- *Tawagin gamit ang mouse*: kapag inilipat ang pointer sa kanang itaas na sulok, agad magsisimula ang saver; habang
  nasa kanang ibabang sulok ito, walang magsisimula.

## Bansa

![Ang Settings box sa pahina nitong Bansa: ang format ng petsa, ang oras, ang unang araw ng linggo, ang kalendaryo at isang halimbawa](shots/settings-country.svg)

- *Format petsa*: ang pagkakasunod-sunod ng pagsulat ng mga petsa, o *Sarili* na may format na isinulat sa linyang
  *Sariling format*.
- *Oras*: 12-oras o 24-oras na orasan.
- *Unang araw*: ang unang araw ng linggo sa mga kalendaryo.
- *Sistema ng kalendaryo* at *Tanaw ng kalendaryo*: aling kalendaryo ang ipinapakita ng Calendar window, at kung
  nasa tabi ito ng Gregorian.

Ipinapakita ng *Halimbawa* ang petsa at oras na nakasulat ayon sa pinili.

## Editor/Viewer

![Ang Settings box sa pahina nitong Editor/Viewer: ang mga opsyon ng editor, ng viewer, ang mga margin, laki ng tab, dulo ng linya at fallback na encoding](shots/settings-editor-viewer.svg)

Kung paano nagsisimula ang bagong window ng editor o viewer. Karamihan sa mga opsyon ng editor ay mapapalitan para sa
isang window mula sa menu nitong *Mga opsyon*.

Mga opsyon ng editor:

- *Gumawa ng backup (.bak)*: pinananatili ng pag-save gamit ang `F2` ang lumang file bilang `NAME.bak`.
- *Nag-a-unindent ang Backspace*: ang `Backspace` sa mga nangunguna na blangko ay bumabalik sa indent ng isang linya
  sa itaas.
- *Awtomatikong bracket*: kapag nag-type ng `(`, `{` o `[`, tina-type din ang kapareha nito.
- *Awtomatikong indent*: ini-indent ng `Enter` ang bagong linya gaya ng nasa itaas.
- *Awtomatikong wrap* at *I-justify sa wrap*: nire-wrap ang linyang na-type lampas sa kanang margin, at ang linyang
  naiwan ay pinalalapad hanggang sa margin.
- *Mga vertical na block*: minamarkahan ang mga block bilang mga column.
- *Optimal na pagpuno*: ang mga blangkong aabot sa tab stop ay isinusulat bilang tab.
- *I-highlight ang linya* at *I-highlight ang column*: hina-highlight ang linya at column ng cursor.
- *Permanenteng block*: nananatiling nakamarka ang block kapag gumalaw ang cursor. *Pinapatungan ang block*, kapag
  naka-off iyon: pinapalitan ng pag-type at pag-paste ang block.
- *I-lock ang file*: may hawak na lock ang editor sa file nito na nakikita ng ibang programa.
- *Nagsisingit ng tab ang Tab key*: nagsisingit ang `Tab` ng tab character, hindi mga space.
- *Mga numero ng linya*: binibilang ang mga linya sa kaliwa.
- *Language server*: ibinubukas ng bagong editor ang text nito sa [language server](editor.md#mga-language-server) na
  pinangalanan para dito ng `lsp.ini`. Naka-off bilang default, dahil nagsisimula ito ng isang programa.
- *Strip ng opsyon*: ipinapakita ng ilalim na frame ang mga opsyon ng window, at pinapalitan ng click ang isa.

Mga opsyon ng viewer: binubuksan ng *Hex mode* ang mga file sa hex, nire-wrap ng *I-wrap ang linya* ang mahahabang
linya, at ang *Strip ng opsyon* ay gaya ng sa editor.

- *Kaliwang margin*, *Kanang margin*, *Talata*: ang mga margin para sa [paghubog ng talata](editor.md#mga-margin).
- *Laki ng tab*: ang lapad ng isang tab.
- *Dulo ng linya (editor)*: ang dulo ng linyang ibinibigay sa bagong file.
- *Fallback na encoding*: kung paano binabasa ng editor ang file kapag hindi ito UTF-8.

## Uri ng viewer

![Ang Settings box sa pahina nitong Uri ng viewer: bawat uri ng file na espesyal na ipinapakita ng F3, na may box para i-on ito at ang mga file mask nito](shots/settings-viewer-types.svg)

Aling mga file ang ipinapakita ng `F3` bilang iba maliban sa text nila: Markdown, reStructuredText at HTML bilang
pahina, PDF bilang text nito, mga larawan bilang larawan, CSV at TSV bilang talahanayan, at mga structured na file
(JSON, YAML, TOML, XML) bilang puno. Bawat isa ay may box para i-on ito at isang linya ng
[mga file mask](panels.md#mga-mask-ng-file) na nagsasabi kung aling mga file ang sakop nito. Ang *Mga SQLite database* ay ang
mask ng mga file na bubuksan bilang database.

## File panel

![Ang Settings box sa pahina nitong File panel: ang gawi at mga opsyon sa display ng mga panel, ang kanang button, at ang pag-alala sa setting ng direktoryo](shots/settings-file-manager.svg)

Gawi:

- *Kusang palitan ang direktoryo*: sumusunod ang panel sa cursor sa puno sa tabi nito.
- *Drag and drop sa mga column*: maaaring i-drag palabas ng panel ang mga file gamit ang mouse.
- *Tumunog pagkatapos kumopya*: tumutunog ang bell ng terminal kapag natapos ang kopya.
- *Binubuksan ng ENTER ang archive*: pumapasok ang `Enter` sa archive bilang direktoryo.
- *Nagma-mount ng image ang ENTER*: ang `Enter` sa file na `.iso` o `.img` ay nagma-mount at nagbubukas nito.
- *Pinipili ng SPACE*, *Nagbubura ng file ang DEL*, *BS - sa itaas na direktoryo*: gumagana ang mga key na ito sa
  panel habang walang laman ang command line.
- *Gamitin ang ←/→ key*: ang mga arrow, `Home` at `End` ay nag-e-edit ng command line na may text. Kapag naka-off,
  ginagawa nila ito gamit ang `Shift`.
- *Kusang i-refresh ang panel*: binabasa muli ng panel ang direktoryo nito kapag nagbago ito sa disk.
- *Inililipat ng F8 sa Basurahan*: inililipat ng `F8` ang mga file sa Basurahan sa halip na burahin.
- *Ipasa sa desktop ang ibang file*: ang `Enter` sa file na walang itinakdang programa ay binubuksan ito sa
  application ng desktop.
- *Bumalik sa huling puwesto*: kapag bumalik sa direktoryo, ibinabalik ang cursor kung saan ito iniwan.
- *Lapad ng Miller column*: ang lapad ng isang column sa Miller view.

Display:

- *Mga pamagat ng column*: hanay ng pamagat sa ibabaw ng mga column.
- *Divider ng info*: isang linya sa ibabaw ng mga kabuuan sa ilalim ng listahan.
- *Karakter na tanda* at *Tanda*: minamarkahan ng tanda ang markadong file, at kung aling tanda.
- *Linya ng target ng link*: isang linya sa ilalim ng panel ang nagpapakita kung saan nakaturo ang symbolic link.
- *Mga flag ng opsyon*: ipinapakita ng ilalim na frame ang mga opsyon ng panel, at pinapalitan ng click ang isa.
- *Git status*: sa git work tree, ang status ng bawat file, at ang branch sa pamagat.

Pinipili ng *Kanang button* kung ano ang ginagawa ng kanang button ng mouse sa panel: buksan ang context menu, o
markahan ang mga file. Pinipili ng *Tandaan ang setting ng direktoryo* kung aling mga direktoryo ang may sariling ayos,
view, mga column at file mask.

## Info panel

![Ang Settings box sa pahina nitong Info panel: ang mga linyang ipinapakita ng information panel, lahat ay may tsek](shots/settings-drive-info.svg)

Aling mga linya ang ipinapakita ng information panel (`Ctrl+L`): ang pangalan ng direktoryo, ang mga kabuuan nito, ang
file sa ilalim ng cursor, mga detalye ng media, ang laki, bakanteng espasyo at label ng volume, ang memory ng
makina, at ang information file ng direktoryo.

## Default ng panel

![Ang Settings box sa pahina nitong Default ng panel: ang ayos, ang mga linya sa ilalim ng listahan, ang kaliwang panel at ang panel mode](shots/settings-panel-defaults.svg)

Kung paano nagsisimula ang mga panel ng bagong file manager.

- *Ayos ayon sa* at *Baligtad na ayos*: ang pagkakasunod-sunod ng paglista ng mga file.
- *Laki ng direktoryo*: binibilang at ipinapakita ang laki ng bawat direktoryo.
- *Kasalukuyang file*, *Mga napiling file*, *Mga kabuuan*, *Bakanteng espasyo*: ang mga linya sa ilalim ng listahan.
- *I-highlight ang mga file*: kinukulayan ang mga file ayon sa uri nila.
- *Mga executable muna* at *Mga archive muna*: nauuna sa listahan ang mga file na iyon.
- *Kaliwang panel sa bagong Manager ay*: file panel, ang information panel, puno, o wala.
- *Panel mode*: ang simple, detalyado o list na view.

## Mga column

![Ang Settings box sa pahina nitong Mga column: ang mga column para sa disk, para sa paghahanap ng file at para sa archive](shots/settings-column-defaults.svg)

Aling mga column ang ipinapakita ng panel sa detalyadong view nito, na hiwalay para sa tatlong uri ng listahan. Binabago
ng `Alt+K` ang mga ito para sa isang panel; tingnan ang [Columns setup](panels.md#setup-ng-mga-column).

- *Disk drive*: isang direktoryo sa disk o sa isang server. Ang mga column ay *Laki*, *Mga attribute*, *Mga link* (ilang
  pangalan ang file), *May-ari* at *Petsa*.
- *Hanap*: ang listahang pinupuno ng [Find file](panels.md#hanapin-ang-file) sa isang panel. Pareho ang mga column.
- *Mga archive*: sa loob ng archive. *Orihinal na laki*, *Laking naka-pack*, *Ratio* (gaano ito na-pack), *Mga
  attribute*, *May-ari* at *Petsa*.

## Highlight

![Ang Settings box sa pahina nitong Highlight: ang mga file mask ng limang grupong kinukulayan ng mga panel](shots/settings-highlight-groups.svg)

Ang [mga file mask](panels.md#mga-mask-ng-file) ng limang grupong kinukulayan ng mga panel: *Mga larawan*, *Audio at video*,
*Mga dokumento*, *Source code* at *Pansamantala*. Ang file na tumutugma sa mask ng isang grupo ay inililista sa kulay
ng grupong iyon habang may tsek ang *I-highlight ang mga file* para sa panel. Ang mga kulay mismo ay sa tema, binabago sa
*Mga opsyon > Mga Kulay* ([Mga kulay](customizing.md#mga-kulay)).

Kinukulayan ng mga grupong ito ang mga pangalan sa mga panel; kung anong mga kulay ang ibibigay sa text sa loob ng
file sa viewer at editor ay itinatakda sa `highlight.ini` ([Syntax highlighting](editor.md#syntax-highlighting)).

## Komunikasyon

![Ang Settings box sa pahina nitong Komunikasyon: ang mga oras ng koneksyon, mga kinuhang file, integrasyon sa desktop, mga opsyon ng ssh at mga abiso](shots/settings-remote.svg)

- *Keep-alive bawat*: gaano kadalas magpapadala ng mensahe para panatilihing bukas ang koneksyon sa server.
- *Paghihintay sa pagkonekta*: gaano katagal maghihintay sa sagot ng server.
- *Isara ang idle na koneksyon*: gaano katagal nananatiling bukas ang koneksyong hindi ginagamit.
- *Tingnan ang pagbabago bawat*: gaano kadalas sinusuri ang direktoryo ng server para sa mga pagbabago.
- *Ibinabalik ang kinuhang file na binago ng programa*: kung ia-upload muli ang ganoong file: pagkatapos magtanong,
  palagi, o hindi kailanman.
- *Desktop integration*: aling mga serbisyo ng desktop ang gagamitin para sa mga volume, link at pagbubukas ng file.
- *Mga opsyon ng ssh ng remote shell*: mga salitang idinadagdag sa `ssh` command ng bawat remote shell.
- *Abisuhan kapag natapos nang walang nanonood ang mahabang operasyon*: kung paano sasabihan ang desktop na natapos
  na ang mahabang operasyon habang nasa background ang terminal.

## Mga tool

![Ang Settings box sa pahina nitong Mga tool: ang mga identity file ng age, at kung gaano kadalas bumabasa ang process list, mga service at system monitor](shots/settings-tools.svg)

- *Mga identity file ng age*: ang mga key file na ginagamit ng `age` sa pag-decrypt.
- *Process list bawat*, *Mga service bawat*, *System monitor bawat*: gaano kadalas nagre-refresh ang mga window na
  iyon.
- *Service manager*: aling service manager ang kinakausap ng Services window.
- *Unang linya ng journal sa F3*: gaano karami sa log ng isang service ang binubuksan ng `F3`.
