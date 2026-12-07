# Edîtor

`F4` pelê di bin nîşankerê de di edîtorê de vedike. Her ferman di menuya *Edîtor* de jî heye, ku dema edîtorek vekirî be li ser rêza menuyê ye.

![Edîtor li ser pelekî Python: nivîs rengkirî, û rêz, stûn, dawiya rêzê û kodkirin li ser çarçoveya jêrîn](shots/editor.svg)

## Bişkojk

| Bişkojk | Çi dike |
|---|---|
| `F2` | Tomar dike |
| `Shift+F2` | Bi navekî din tomar dike |
| `Ctrl+F4` | Edîtorê digire; heke nivîs hatibe guhertin berî wê dipirse |
| `Alt+Backspace` | Vedigerîne |
| `Alt+Shift+Backspace` | Dîsa dike |
| `Ctrl+Y` | Rêzê jê dibe |
| `Ctrl+Backspace` | Peyva li çepê jê dibe |
| `Ctrl+N` | Rêzekê datîne |
| `F7`, `Ctrl+F7` | [Lêgerîn û guhertin](#lêgerîn-û-guhertin) |
| `Alt+G` | [Çûna rêzekê](#çûna-rêzekê) |
| `Alt+PgUp` | Pelên ku berê hatine guhertin lîste dike |

## Vekirina pelekê

| Bişkojk an tomar | Çi vedike |
|---|---|
| `F4` | Pelê di bin nîşankerê de |
| `Alt+F4`, `Ctrl+K`, *Pel > Guherîn > Bi edîtora din* | Pelê di bin nîşankerê de di edîtora din de: li jêr binêre |
| `Shift+F4`, *Pel > Guherîn > Pelê nû biguherîne* | Pelekî ku tu di [qutiya pelan](dialogs.md#hilbijartina-pelekê) de bi nav dikî. Navekî ku hê tune be dema tomar bikî tê çêkirin |
| *Pel > Guherîn > Veke* | Pelekî ku tu di qutiya pelan de hildibijêrî, bêyî rêveberê pelan. Navekî ku hê tune be dema tomar bikî tê çêkirin |
| `Alt+PgUp` | Pelek ji lîsteya pelên ku berê hatine guhertin |

`F4` edîtora Navigator bi kar tîne, û *Bi edîtora din* bernameyeke din: ya ku `editors.ini` ji bo pelê dide ([girêdanên pelan](user-menu.md#girêdanên-pelan)), an na lîsteyek ji edîtorên di termînalê de saz kirî, wekî `vim` an `nano`, û ya tu hildibijêrî di paceyeke xwe de dixebite. Dema *Edîtora hundirîn* di rûpela [Pergal](settings.md#pergal) a mîhengan de nîşankirî nebe, herdu bişkojk cih diguherin: `F4` bernameya `editors.ini` dimeşîne, an na `$EDITOR`, û *Bi edîtora din* edîtora Navigator bi kar tîne. `Ctrl+K` ji bo wê ye ku gelek rêveberên paceyan termînalê bi `Alt+F4` digirin.

`F4` li ser peldankekê [taybetiyên pelê](file-operations.md#taybetiyên-pelan) vedike.

Pelê ku berê hatibe guhertin li cihê ku te hiştibû vedibe.

## Blok û pano

`Shift` bigire dema nîşankerê dixebitînî, an bi mişkê bikişîne, da ku blokekê nîşan bikî.

| Bişkojk | Çi dike |
|---|---|
| `Ctrl+Ins`, `Ctrl+C` | Blokê kopî dike |
| `Shift+Del`, `Ctrl+X` | Blokê jê dike |
| `Shift+Ins`, `Ctrl+V` | Pê ve dike |
| `Ctrl+Del` | Blokê jê dibe |
| `Alt+Shift+I`, `Alt+Shift+O` | Blokê tê de dibe û ji tê derdixe |
| `Alt+Shift+U`, `Alt+Shift+L` | Blokê dike tîpên mezin, tîpên biçûk |
| `Alt+T` | Rêzên blokê rêz dike |
| `Alt+H` | Blokê vedişêre an nîşan dide |

[Kopîkirin û pêvekirin](clipboard.md) rave dike ka kîjan bişkojkên kopîkirin û pêvekirinê di kîjan termînalê de dixebitin.

Binmenuya *Vebijark* tevgera vê paceyê diguherîne, wekî tê-dabirina bixweber, hejmarên rêzan û rengkirina hevoksaziyê. Ya edîtora nû pê dest pê dike di rûpela [Edîtor/Nîşander](settings.md#edîtornîşander) a mîhengan de tê danîn.

## Lêgerîn û guhertin

`F7` nivîsê dibîne û `Ctrl+F7` dewsa wê diguherîne. `Shift+F7` lêgerîna dawîn dubare dike, bi guhertinê jî.

Qutî bi texmînekê dest pê dike ka tu li çi digerî: nivîsa nîşankirî heke di yek rêzê de be, an na peyva di bin nîşankerê de.

![Qutiya Guhertinê ya edîtorê: nivîsa lêgerînê, nivîsa nû, vebijark, alî, qad û destpêk](shots/editor-replace.svg)

- *Lêgerîn* nivîsa lêgerînê ye. `Down` li ser rêzê dîroka lêgerînên berê vedike.
- *Nivîsa nû*, dema tê guhertin, ya ku dikeve dewsa wê ye.

### Vebijark

- *Mezin/biçûk cuda* tîpên mezin ji yên biçûk cuda dike.
- *Tenê peyvên temam* matchekê ku beşek ji peyveke dirêjtir e derbas dike.
- *Dema guhertinê bipirse* berî her guhertinê dipirse: *Erê*, *Na*, *Hemû* ji bo vê û her yeka paşê, an *Betal*.

### Li ku bigere

- *Alî*: *Şandin* ber bi dawiya nivîsê, an *Paş* ber bi destpêka wê.
- *Qad*: *Hemû nivîs* tevahiya nivîsê digere, *Nivîsa hilbijartî* tenê blokê nîşankirî.
- *Destpêk*: *Ji destpêkê* ji destpêka qadê dest pê dike, *Ji nîşankerê* ji nîşankerê.

### Guhertin

*OK* yekem hevhatinê diguherîne. *Hemû guherîne* hemûyan diguherîne, û dibêje çend hatin guhertin. Her guhertin bi tena serê xwe dikare were vegerandin.

### Benda lêgerînê

`Ctrl+F` û `Ctrl+R` li şûna qutiyê bendekê di nav paceya edîtorê de vedikin. Dema tu dinivîsî dibîne, her hevhatina li ser dîmenderê ronî dike, û dikare bi bêjeya birêkûpêk bigere.

## Çûna rêzekê

![Qutiya Here rêzê bi 120, hejmara ku te herî dawî nivîsî, di rêza xwe de](shots/go-to-line.svg)

`Alt+G` hejmareke rêzê dipirse û nîşankerê dibe wê rêzê. Rêz ji 1 têne hejmartin. Qutî bi hejmara ku te herî dawî nivîsî vedibe.

## Kenar

![Qutiya Kenarên formatê: kenarê çepê 0, kenarê rastê 72 û tê-dabirina paragrafê 4](shots/margins.svg)

*Edîtor > Paragraf > Kenar* sê hejmarên ku formatkirina paragrafê di navbera wan de dixebite datîne. Tenê ji bo vê paceya edîtorê derbas dibin; nirxên destpêkê ji sazkirina edîtorê tên.

- *Kenarê çepê* stûna ku her rêz jê dest pê dike ye.
- *Kenarê rastê* stûna dawîn e ku rêzek dikare pê bigihîje.
- *Paragraf* stûna ku rêza yekem a paragrafê jê dest pê dike ye.

Da ku paragrafekê format bikî, wê wekî blokê nîşan bike û `Alt+J` bitikîne da ku rast bike, `Alt+L` da ku bi kenarê çepê ve bike, `Alt+R` bi yê rastê ve, an `Alt+C` da ku bike navîn. Tevahiya blokê wekî yek paragraf tê dîtin.

## Rengkirina hevoksaziyê

Edîtor û nîşander nivîsa bernameyekê, rûpeleke webê, pelekî veavakirinê û gelekên din bi ya ku her beş e rengîn dikin. Rengkirina pelê bi navê wî di `highlight.ini` de tê diyar kirin, û ji bo skrîptekî bê dawiya nas bi rêza wî ya yekem, wekî `#!/bin/sh`: *Vebijark > Pelê ronîkirinê* wî pelî di edîtorê de vedike.

```ini
[*.conf]
lexer = ini

[*.txt]
lexer = none
autowrap = on
right_margin = 72
```

- Her beş [maskeya pelan](panels.md#maskên-pelan) e. Beşa yekem a bi pelê re li hev tê û `lexer` dide zimên hildibijêre; pelê ku tu beş nagire ji Pygments re tê hiştin da texmîn bike.
- `lexer` navê zimên e, wekî Pygments dide (`python3 -m pygments -L lexers` wan lîste dike). `none` tiştekî rengîn nake; `auto` dihêle Pygments ji nav û naverokê texmîn bike.
- Beşek dikare vebijarkên edîtorê jî ji bo wan pelan deyne, bi navên ku di beşa `[editor]` a `navigator.ini` de hene: `auto_indent`, `insert_tabs`, `line_numbers`, `soft_wrap`, `autowrap`, `right_margin`, `line_ending` û yên din. Her yek ji beşa yekem a li hev tê û wê datîne tê. Şiroveyên pelê bi xwe hemûyan lîste dikin. Pelê ku berê hatibe guhertin vebijarkên ku pê re hiştibû diparêze.

Ji bo paceyekê, *Edîtor > Cureyê pelê* (`Ctrl+Shift+H`) zimanekî din hildibijêre, û *Edîtor > Vebijark > Rengkirina hevoksaziyê* rengkirinê vedike û digire. Reng yên temayê ne.

## Pêşdîtina parvekirî

*Edîtor > Vebijark > Pêşdîtina parvekirî* (`Ctrl+Shift+P`, an `‖` li ser çarçoveya jêrîn) pelê Markdown an HTML li rastê nivîsa wî rendekirî nîşan dide, wekî [dîtina markupê](viewer.md#ya-ku-bi-taybetî-nîşan-dide) ya `F3` nîşan dide, û bi ya tu dinivîsî re nû dihêle. Aliyê rendekirî li pey nivîsê diçe: serê wî ew beş e ku rêza yekem a nivîsê ya li ser dîmenderê tê de ye. Rêza di navbera herduyan de bikişîne da ku yek ji wan fireh bike; du-tikandin dîsa wan wekhev parve dike. Ev tomar ji bo pelên din gewr e. Pel dîsa bi parvekirina ku te hiştibû vedibe.

![Edîtor li ser pelekî Markdown: nivîs li çepê, heman nîşe rendekirî li rastê](shots/editor-preview.svg)

## Pêşkêşkarên zimên

Pêşkêşkarê zimên bernameyek e ku zimanekî fam dike -- Python, C, Rust, Go, TypeScript û yên din -- û dibêje çi di nivîsekê de xelet e dema tê nivîsandin. Dema *Edîtor > Vebijark > Pêşkêşkarê zimên* vekirî be, edîtor nivîsê li ser pêşkêşkara wê cureyê pelê vedike, ya tu dinivîsî jê re dişîne, û tiştê pêşkêşkar radigihîne bin-xet dike. Dema *Hejmarên rêzan* vekirî be, nîşanek li kêleka hejmarê rêzê nîşan dide: çewtiyek, hişyariyek, an notek.

Pêşkêşkar navên di nivîsê de jî dizane: li ku hatine pênase kirin, li ku têne bikaranîn, û çi ne.

| Bişkojk | Çi dike |
|---|---|
| `Alt+Down` | Dibe pirsgirêka paşê, bi dorê ji yekemê dest pê dike; peyama wê di derbasbûnê de tê nîşandan |
| `Alt+Up` | Dibe ya berê |
| `F12` | Dibe cihê ku navê di bin nîşankerê de lê hatiye pênase kirin, pelê wî vedike heke yekî din be -- di projeyekê de, di tabekê ya paceya projeyê de; çend cih di qutiyekê de têne pêşkêş kirin |
| `Shift+F12` | Her cihê ku navê di bin nîşankerê de tê bikaranîn, di qutiyekê de; yekê hilbijêre da biçî wî |
| `Ctrl+Alt+Left` | Vedigere cihê ku `F12` an referansa dawîn jê hat girtin; dîsa ji bo ya berê |
| `Ctrl+Shift+I` | Pêşkêşkar derbarê navê di bin nîşankerê de çi dibêje -- cureyê wî, belgekirina wî -- li kêleka wî, heta bişkojka paşê |
| `Ctrl+Space` | Navên ku dikarin li nîşankerê bikevin, di qutiyekê de li bin wî; nivîsandin lîsteyê teng dike, `Enter` ya hilbijartî li şûna navê dest pê kirî datîne. Yek tenê tavilê dikeve |
| `Ctrl+Shift+Space` | Gazîkirina ku nîşanker tê de ye: parametreyên wê, ya tê nivîsandin cuda |
| `Ctrl+Alt+L` | Nivîsê wekî pêşkêşkar rêz dike: tê-dabirin, valahî, şikandina rêzan. Bi blokekê nîşankirî, tenê rêzên wî, heke pêşkêşkar bikaribe |
| `Shift+F6` | Navê di bin nîşankerê de ji nû ve nav dike: navê nû dipirse, paşê li her cihê ku tê bikaranîn diguherîne |
| `Alt+Enter` | Pêşkêşkar li vir çi pêşniyar dike ku bike -- pirsgirêka di bin nîşankerê de rast bike, importan paqij bike -- di qutiyekê de; yekê hilbijêre da bike |

Ya ku ev diguherînin di edîtorê de tê guhertin, tu carî rasterast li ser dîskê nîn e: pelê ku guherîn digihîjê û vekirî nîn e di paceyeke xwe de tê vekirin, nivîs hatî guhertin û netomarkirî, da ku tu lê binêrî û tomar bikî -- an li wir bi yek gav ji bo her pelî vegerînî. Temamkirinek ku import dixwaze wê jî tîne, di heman gava vegerandinê de.

Hin ji wan bi xwe tên dema tu dinivîsî: piştî `.` qutiya navan vedibe, û piştî `(` parametreyên gazîkirinê li kêleka nîşankerê têne nîşandan û dema tu koman dinivîsî ji yekê diçin ya din -- kîjan tîp vê dikin hilbijartina pêşkêşkar e.

Hemû li ser *Edîtor > Pêşkêşkarê zimên* in û, bi tikandina rastê di nivîsê de, li ser *Amûrên pêşkêşkarê zimên*, bi *Pirsgirêk* (`Ctrl+Alt+P`), ku her pirsgirêka di nivîsê de di qutiyekê de lîste dike da yekê hilbijêrî. Rawestandina mişkê li ser peyveke bin-xet peyama wê jî nîşan dide. `Ctrl+Shift+I` û `Ctrl+Shift+Space` tenê di termînalekê de digihîjin Navigator ku protokola klavyeya kitty dizane; li derên din menuyê bi kar bîne.

Vebijark ji bo edîtora nû girtî ye; *Pêşkêşkarê zimên* di *Vebijark > Veavakirin > Edîtor/Nîşander* de wê ji bo hemûyan vedike. Kîjan pêşkêşkar ji bo kîjan pelî dixebite `lsp.ini` ye, li kêleka `navigator.ini`, ku *Vebijark > Pelê pêşkêşkarên zimên* vedike:

```ini
[*.py;*.pyi]
command = pylsp
language = python
roots = pyproject.toml;setup.py;.git
```

- Her beş [maskeya pelan](panels.md#maskên-pelan) e; ya yekem a bi pelê re li hev tê pêşkêşkar hildibijêre.
- `command` rêza fermanê ya pêşkêşkar e. Vala, an `none`, tê wateya ku ji bo wan pelan pêşkêşkar tune.
- `language` navê zimên e wekî pêşkêşkar nas dikin.
- `roots` navê pel an peldankan dide ku peldanka jorîn a projeyekê nîşan dikin, ji peldanka pelê ber bi jor ve têne lêgerîn. Pêşkêşkar ji bo her projeyê carekê tê destpêkirin û ji hêla her pelê wê ve tê parvekirin, û deqeyek piştî girtina pelê wê yê dawîn tê sekinandin.

Pelê pêşkêşkarên asayî lîste dike: `pylsp`, `clangd`, `rust-analyzer`, `gopls`, `typescript-language-server`, `bash-language-server`, `lua-language-server` û `jdtls`. Ew ne beşek ji Navigator in: yên tu dixwazî saz bike. Yê saz nekirî carekê tê gotin, dema pelek yekem car wî dixwaze. Tenê pelên li ser dîskê li ser pêşkêşkarekê têne vekirin; pelê li ser dîskeke dûr an di arşîvekê de wekî berê tê guhertin.

## Proje

![Proje: dara peldanka wê li çepê, du pel di tabên de, û nivîsa ya duyemîn](shots/project.svg)

*Pel > Proje > Veke* peldankekê ji [darekê](trees.md#guhertina-peldankê) hildibijêre û wê wekî projeyekê vedike: paceyeke edîtorê bi pelên peldankê di darekê de li çepê û tabekê ji bo her pelê vekirî li jora nivîsê. Peldank dikare li ser dîskê be an li her derê ku panelek digihîje, wekî pêşkêşkarekî SFTP, arşîvek an konteynerek; pelê ji dîskeke din tê anîn û dema tu tomar bikî tê vegerandin, wekî `F4` li wir dike.

| Bişkojk an mişk | Çi dike |
|---|---|
| `Enter` an du-tikandin li ser pelekî di darê de | Wî di tabekê de vedike, an tabê wî tîne pêş |
| `Enter` li ser peldankekê, `+`, `-` | Çiqil vedike an digire |
| `Alt+F1` | Di navbera darê û nivîsê de digere |
| `Ctrl+Tab`, `Ctrl+Shift+Tab` | Tabê paşê, ya berê |
| Tikandinek li ser tabekê | Pelê wê nîşan dide |
| Tikandinek li ser `×` ya tabekê | Wê digire; heke nivîs hatibe guhertin berî wê dipirse |
| Kişandina tabekê | Wê li ser rîbanê dibe |
| Tikandina rastê li ser tabekê | *Bigire*, *Hemûyan bigire*, *Yên din bigire* |
| Kişandina rêza di navbera darê û nivîsê de | Darê fireh an teng dike; du-tikandin wê vedigerîne |
| `Ctrl+R`, `Ctrl+H` di darê de | Darê dîsa dixwîne; pelên xala-destpêk nîşan dide an vedişêre |

Her tab nîşanker, blok, nîşan û vegerandina xwe diparêze, û `F2`, lêgerîn û menuya *Edîtor* li ser tabê nîşandayî dixebitin. `Ctrl+F2` her tabê guherî tomar dike. Girtina paceyê ji bo her pelê guherî li pey hev dipirse.

*Pel > Proje > Lîste* projeyên ku berê hatine vekirin lîste dike, nûtirîn pêşî, wekî lîsteya pelên ku berê hatine guhertin dike (`Space` yekê dişopîne, `Delete` wê ji bîr dike). Proje dîsa wekî te hiştibû vedibe: tabên wê, ya nîşandayî, cihê her pelê, firehiya darê û çiqilên wê yên vekirî. Pênc projeyên dawîn ên hatine vekirin li dawiya menuya *Proje* bi xwe jî têne lîste kirin, ji `1` heta `5` hejmartî.
