# Lêdêr

Pêveka lêdêrê dema ku hûn dixebitin muzîkê li paşxanê lê dixe: di panelekê de stranan an peldankên tevahî nîşan bikin
û wan lê bixin, û pencereyeke biçûk rêzê nîşan dide. Ew [mpv](https://mpv.io) bi kar tîne, ku divê sazkirî be (pakêta
`mpv`); bê wê ferman gewr in û sedemê dibêjin.

## Lêxistin

`Amûr > Pêvek > Rêzê lêxe`, an menuya klîka rast a pelekî dengî an peldankekê (di bin *Pêvek* de):

| Ferman | Çi dike |
|---|---|
| *Hilbijartî lêxe* | Pelên nîşankirî (an yê ku nîşanker li ser e) niha lê dixe, li şûna tiştê ku di rêzê de bû |
| *Li rêzê zêde bike* | Wan li dû tiştê ku di rêzê de ye zêde dike; heke tiştek lê nexe, wan lê dixe |
| *Lêdêrê nîşan bide* | Pencereya rêzê vedike |
| *Rawestîne* | Lêxistinê radiwestîne û rêzê vala dike |

Peldank bi tevahî, bi her tiştê ku tê de ye, tê lêxistin. Lîsteyên lêxistinê (`.m3u`, `.pls`, `.cue`) wekî ku hatine
amadekirin tên lêxistin.

## Pencereya lêdêrê

Pencere nîşan dide ka çi lê dide, heta ku derê çûye, asta dengê û rêzê (`▶` strana ku lê dide nîşan dike). Girtina
pencereyê muzîkê radinawestîne; *Lêdêrê nîşan bide* wê dîsa vedike. Bişkojkên wê:

| Bişkojk | Çi dike |
|---|---|
| `Space` | Rawestandina demkî, an dîsa lêxistin |
| `Enter` | Strana ku nîşanker li ser e lêxe |
| `Ctrl+Right` / `Ctrl+Left` | Strana pêş / berê |
| `Right` / `Left` | Ber bi pêş / paş ve biçe (5 çirke) |
| `Gray +` / `Gray -` | Dengê bilind / nizm bike |
| `Ins` | Hilbijartina panelê li rêzê zêde bike |
| `Del` | Strana ku nîşanker li ser e ji rêzê derxe |

Heman ferman di menuya *Lêdêr* a pencereyê de jî hene, û bişkojkên wan dikarin di
`Vebijark > Veavakirin > Girêdanên bişkojkan` de werin guhertin.

## Dema ku Navigator diqede

Muzîk radiweste. Heke `stop_on_exit` girtî be, ew lê dide, û Navigatora din a ku dest pê dike heman rêzê didomîne.

## Mîheng

Di `navigator.ini` de, di beşa `[plugin_player]` de:

| Mîheng | Çi dike |
|---|---|
| `enter_plays` | `Enter` li ser pelekî dengî wî lê dixe, li şûna tiştê ku `extensions.ini` dibêje (di destpêkê de girtî) |
| `stop_on_exit` | Dema ku Navigator diqede muzîk radiweste (di destpêkê de vekirî) |
| `mpv_options` | mpv bi çi tê destpêkirin (di destpêkê de `--no-video`: tenê deng) |
| `seek_seconds` | `Left` û `Right` çiqas diçin (5) |
