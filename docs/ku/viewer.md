# Nîşander

`F3` pela di bin nîşankerê de nîşan dide, bêyî ku wê biguherîne. Çiqas mezin be jî, tavilê vedibe.

![Nîşander li ser pelekî Python: nivîsa wî bi reng e û cihê di pelê de li ser çarçoveya jêrîn e](shots/viewer.svg)

## Bişkojk

| Bişkojk | Çi dike |
|---|---|
| `Up`, `Down`, `PgUp`, `PgDn` | Dihejîne |
| `F2` | Rêzên dirêj dişkîne an şikandinê rawestîne |
| `F4` | Di navbera nivîs, hex û dump de diguherîne |
| `F5` | Diçe navnîşanekê |
| `F6` | Parzûna tîpan diguherîne |
| `F7` | Dinihêre; `Shift+F7` dîsa dinihêre, `Ctrl+F7` berepaş |
| `Shift+F3` | Pelekî Markdown, HTML an mîna wan wekî rûpel nîşan dide, an wekî çavkaniya wî |
| `Shift+F4` | Pelê diguherîne |
| `Shift+F5` | Pelê bi navekî din tomar dike |
| `Shift+F6` | Kodkirina ku nivîs pê tê xwendin hildibijêre |
| `Ctrl+T` | Dawiya pelekî ku mezin dibe dişopîne |
| `Ctrl+G` | Tenê rêzên ku bi nivîsekê re li hev tên nîşan dide |
| `Alt+PgDn` | Pelên ku berê hatine dîtin lîste dike |
| `Esc`, `F3` | Nîşanderê digire |

![Heman pel di moda hex de: ofset, bayt û tîpên wan](shots/viewer-hex.svg)

Heman ferman di menuya *Dîtin* de ne, ku heta nîşanderek vekirî be li ser rêza menuyê ye.

Di moda hex de hûn dikarin baytan biguherînin: ji ser wan rakamên hex binivîsin, an `Tab` bitikînin û tîpan binivîsin. `Shift+F2` guherînan di pelê de tomar dike.

## Vekirina pelekî

| Bişkojk an tomar | Çi dike |
|---|---|
| `F3`, *Pel > Dîtin > Wek heye* | Pelê di bin nîşankerê de bi şêweya ku cureyê wî çêtirîn nîşan dide, li jêr, nîşan dide |
| `Alt+F3`, *Pel > Dîtin > Bi nîşandera din* | Wî di nîşandera Navigator de nîşan dide, tu car wekî tablo, arşîv an bi bernameya `viewers.ini` nîşan nade |
| *Pel > Dîtin > Wekî nivîs*, *Wekî Hex* | Nîşanderê di moda nivîs an hex de vedike |
| *Pel > Dîtin > Wekî danegeh* | Pelekî dBase an SQLite wekî [tablo](#tablo) vedike, çi navê wî be jî |
| *Pel > Dîtin > Wekî tablo* | Pelekî CSV an TSV wekî tablo vedike |
| *Pel > Dîtin > Veke* | Pelekî ku hûn di [qutiya pelan](dialogs.md#hilbijartina-pelekê) de hildibijêrin nîşan dide, bêyî rêveberê pelan |
| `Alt+PgDn` | Pelekî ji lîsteya pelên ku berê hatine dîtin nîşan dide |

`F3` pelekî dBase, SQLite an CSV wekî tablo vedike û diçe nav arşîvekê, mîna `Enter`. Wekî din, gava `viewers.ini` bernameyekê ji bo pelê bi nav dike, ew bername wî nîşan dide ([girêdana pelan](user-menu.md#girêdanên-pelan)); wekî din nîşandera Navigator wî nîşan dide. Gava li ser rûpela [Pergal](settings.md#pergal) a mîhengan *Nîşandera hundirîn* nîşankirî nebe, `F3` bernameya `viewers.ini` dixebitîne, wekî din `$PAGER`.

`F3` li ser peldankekê mezinahiya her tiştê tê de dihejmêre.

## Ya ku bi taybetî nîşan dide

Hin pel wekî tiştekî ji nivîsa xwe cuda tên nîşandan. `Shift+F3`, an *Dîtin > Dîtina nîşankirinê*, di navbera wê û nivîsa pelê de diguherîne; nîşanek li ser çarçoveya jêrîn, mîna `{Markdown}`, heta ku hûn nivîsê dibînin xêzkirî ye, û tikandin li ser wê jî diguherîne.

![Pelekî Markdown wekî rûpel: sernavek bi xêz, paragrafek, lîsteyek bi xalan û tabloyek, û {Markdown} li ser çarçoveya jêrîn](shots/markup-view.svg)

- **Markdown û HTML** wekî rûpel têne nîşandan: sernav, lîste, tablo, gotin û blokên kodê hatine rêzkirin, û paragraf li gorî firehiya paceyê hatine rijandin. Termînala we dikare girêdanek li ser rûpelê veke. Lêgerîna bi `F7` nivîsa pelê bi xwe dinihêre û cih li ser rûpelê nîşan dide.
- Bi [pêveka](plugins.md) *documents*, **pelên reStructuredText, EPUB, Word û OpenDocument** jî wekî rûpel têne nîşandan, û **PDF** wekî nivîsa xwe, rûpel bi rûpel: wêneyên tê de nayên nîşandan, û `F7` nivîsa PDF-ê nabîne, ji ber ku ew di nav pelê de pakkirî ye.
- **Hunera ANSI** (`.ans`) bi rengên xwe tê xêzkirin, wek ku ekraneke DOS an BBS ew xêz dikir: blok û xetên wê yên code page 437, şanzdeh rengên wê yên VGA û livînên nîşanderê. `Shift+F3` li şûna wê kodên wê yên escape nîşan dide.
- **Wêne** li ser termînalekî ku dikare wêneyekî xêz bike, bi protokola grafîkê ya kitty an bi sixel, wekî wêne tê xêzkirin. Piraniya cureyên wêneyan pakêta Python Pillow hewce dikin (`pip install navigator-fm[images]`); bêyî wê tenê PNG li ser kitty tê xêzkirin. Li derekî din baytên wêne tên nîşandan. Gava pirsîna termînalê xelet derkeve, `--graphics` li ser [rêza fermanê](command-line.md#reng-û-tîp) dibêje ku termînal çi dikare bike.
- **JSON, YAML, TOML, XML û lîsteyên taybetiyan** wekî nivîs vedibin, û `Shift+F3` wan wekî [darê daneyan](#darê-daneyan) nîşan dide.
- **Pelên dBase, SQLite û CSV** wekî [tabloya](#tablo) tomaran di paceyeke xwe de vedibin.

Pelê ji 4 MB mezintir, an wêneyê ji 64 MB mezintir, wekî nivîsa xwe tê nîşandan. Mîhengên [Cureyên nîşanderê](settings.md#cureyên-nîşanderê) dibêjin kîjan cure bi taybetî û bi kîjan maskên pelan têne nîşandan.

## Dîtina bilez

`Ctrl+Q` pelê di bin nîşankerê de li şûna panela din nîşan dide, û gava nîşanker diçe wî dişopîne. `Tab` klavyeyê dibe nav dîtinê, ku bişkojkên nîşanderê tê de dixebitin.

![Dîtina bilez li şûna panela rastê: nivîsa pelê LICENSE di bin nîşankera panela çepê de](shots/quick-view.svg)

## Lêgerîn

`F7` pelê dinihêre. `Shift+F7` dîsa dinihêre û `Ctrl+F7` berepaş dinihêre.

![Qutiya Find a nîşanderê: nivîs, heman nivîs wekî baytên hex, vebijark û alî](shots/viewer-find.svg)

- *Lê bigere* nivîsa ku tê lêgerîn e. *Hex* heman lêgerîn e ku wekî baytan bi rakamên hex hatiye nivîsandin; di kîjan rêzê de ku bi ya hûn dixwazin re li hev tê binivîsin.
- *Mezin/biçûk cuda* tîpên mezin ji yên biçûk cuda dike.
- *Peyvên temam* nivîsa ku beşek ji peyvekî dirêjtir e derbas dike.
- *Alî*: *Şandin* ber bi dawiya pelê, an *Paş* ber bi destpêka wî.

Lêgerîna pelekî mezin pêşketina xwe nîşan dide, û *Rawestîne*, `Esc` an `Enter` wê diqedîne.

## Çûna navnîşanekê

`F5` di moda hex de *Navnîşan* dipirse, cihekî di pelê de ku bi hex hatiye nivîsandin, û pelê ji wir nîşan dide.

## Parzûnkirina rêzan

`Ctrl+G`, an *Dîtin > Rêzan parzûn bike*, tenê rêzên ku nivîsekê dihewînin nîşan dide.

![Qutiya Rêzan parzûn bike: nivîsa error, û vebijarkên Bêjeya birêkûpêk, Mezin/biçûk cuda û Berevajî](shots/filter-lines.svg)

- *Bêjeya birêkûpêk* nivîsê wekî bêjeyeke birêkûpêk digire.
- *Mezin/biçûk cuda* tîpên mezin ji yên biçûk cuda dike.
- *Berevajî (rêzên li hev nayên)* rêzên ku wê nahewînin nîşan dide.

## Darê daneyan

`Shift+F3` li ser pelekî JSON, YAML, TOML, XML an lîsteya taybetiyan daneyên wî wekî dar nîşan dide, û `Shift+F3` dîsa vedigere nivîsê. Rêza li jêr rêya girêka di bin nîşankerê de ye.

![Darê daneyan a pelekî JSON: kilîl û nirxên wî, çiqilên panels û servers vekirî, û .panels, rêya girêka di bin nîşankerê de, li jêr](shots/data-tree.svg)

| Bişkojk | Çi dike |
|---|---|
| `F7` | Kilîl û nirxan dinihêre; `Shift+F7` dîsa dinihêre |
| `Ctrl+S` | Gava hûn dinivîsin kilîlekê dibîne |
| `Ctrl+Ins` | Rêya girêkê li pano kopî dike |
| `Ctrl+Shift+C` | Nirxa girêkê li pano kopî dike |
| `Shift+F4` | Pelê diguherîne |
| `Esc` | Paceyê digire |

Menuya *Dane* heman fermanan û *Hemûyan veke* heye.

## Lêgerîna tabloyekê

`F7` di tabloyê de tomaran li nivîsekê dinihêre. `Shift+F7` lêgerînê dubare dike.

- *Lêgerîn* nivîsa ku tê lêgerîn e.
- *Mezin/biçûk cuda* tîpên mezin ji yên biçûk cuda dike.
- *Qad*: *Di qada nîşankerê de* tenê di stûna ku nîşanker tê de ye dinihêre, *Di hemû qadan de* di her stûnê de.
- *Alî*: *Şandin* ji nîşankerê ber bi tomara dawî, *Paş* ber bi tomara yekem, an *Ji destpêkê* ji tomara yekem û pê ve.

## Tablo

Pelekî dBase, SQLite an CSV wekî tabloya tomaran vedibe.

![Pelekî CSV wekî tablo: rêzeke sernavan a pênc stûnan û heşt tomar, û 1/8 li ser çarçoveya jêrîn](shots/table-view.svg)

- `F2` avahiya tabloyê nîşan dide: qad û cureyên wan.
- `F3` li ser qada memo nivîsa memo di qutiyekê de nîşan dide, ku bişkojkên nîşanderê tê de dixebitin.
- `F6` li ser pelekî SQLite pirsekê dipirse. Tenê pirsa ku dixwîne tê xebitandin; pel tu car nayê guherandin.
- `Shift+F6` li ser pelekî CSV an TSV diyar dike ku ew çawa li şaneyan tê qetandin: *Veqetandek* (*Bihnok*, *Xalbihnok*, *Tab*, *Xêza stûnî*, an *Yên din* bi tîpa ku li kêleka wê tê nivîsandin), gelo *Rêza yekem sernav e*, û *Kodkirin*.
