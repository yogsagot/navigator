# Pêşkêşkarên zimên

Pêşkêşkarê zimên bernameyek e ku zimanekî fam dike -- Python, C, Rust, Go, TypeScript û yên din -- û dibêje çi di nivîsekê de xelet e dema tê nivîsandin. Dema *Edîtor > Vebijark > Pêşkêşkarê zimên* vekirî be, edîtor nivîsê li ser pêşkêşkara wê cureyê pelê vedike, ya tu dinivîsî jê re dişîne, û tiştê pêşkêşkar radigihîne bin-xet dike. Dema *Hejmarên rêzan* vekirî be, nîşanek li kêleka hejmarê rêzê nîşan dide: çewtiyek, hişyariyek, an notek.

Pêşkêşkar navên di nivîsê de jî dizane: li ku hatine pênase kirin, li ku têne bikaranîn, û çi ne.

| Bişkojk | Çi dike |
|---|---|
| `Alt+Down` | Dibe pirsgirêka paşê, bi dorê ji yekemê dest pê dike; peyama wê di derbasbûnê de tê nîşandan |
| `Alt+Up` | Dibe ya berê |
| `F12` | Dibe cihê ku navê di bin nîşankerê de lê hatiye pênase kirin, pelê wî vedike heke yekî din be -- di projeyekê de (pêveka *projects*), di tabekê ya paceya projeyê de; çend cih di qutiyekê de têne pêşkêş kirin |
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

Vebijark ji bo edîtora nû girtî ye; *Pêşkêşkarê zimên* di *Vebijark > Mîheng > Pêşkêşkarê zimên* de wê ji bo hemûyan vedike. Kîjan pêşkêşkar ji bo kîjan pelî dixebite `lsp.ini` ye, li kêleka `navigator.ini`, ku *Vebijark > Pelê pêşkêşkarên zimên* vedike:

```ini
[*.py;*.pyi]
command = pylsp
language = python
roots = pyproject.toml;setup.py;.git
```

- Her beş [maskeya pelan](../panels.md#maskên-pelan) e; ya yekem a bi pelê re li hev tê pêşkêşkar hildibijêre.
- `command` rêza fermanê ya pêşkêşkar e. Vala, an `none`, tê wateya ku ji bo wan pelan pêşkêşkar tune.
- `language` navê zimên e wekî pêşkêşkar nas dikin.
- `roots` navê pel an peldankan dide ku peldanka jorîn a projeyekê nîşan dikin, ji peldanka pelê ber bi jor ve têne lêgerîn. Pêşkêşkar ji bo her projeyê carekê tê destpêkirin û ji hêla her pelê wê ve tê parvekirin, û deqeyek piştî girtina pelê wê yê dawîn tê sekinandin.

Pelê pêşkêşkarên asayî lîste dike: `pylsp`, `clangd`, `rust-analyzer`, `gopls`, `typescript-language-server`, `bash-language-server`, `lua-language-server` û `jdtls`. Ew ne beşek ji Navigator in: yên tu dixwazî saz bike. Yê saz nekirî carekê tê gotin, dema pelek yekem car wî dixwaze. Tenê pelên li ser dîskê li ser pêşkêşkarekê têne vekirin; pelê li ser dîskeke dûr an di arşîvekê de wekî berê tê guhertin.
