<!-- source: 712ab3f62a2c -->
# HistoryList

Lîsteya rêzên ku berê hatine nivîsandin, ku bişkojka `▐↓▌` a li kêleka rêzeke têketinê wê li ser wê dadixe: `THistory` û `THistoryWindow` ên Turbo Vision. Tu bişkojkê, `History`-yekê, bi cih dikî; lîste, `HistoryList`-ek, ew e ku ew vedike. Hemû bişkojkên ku heman `history_id` nav dikin yek lîsteyê parve dikin, ku di navbera danişînan de di danegehê de tê parastin.

![Diyaloga "Find" bi dîroka xwe ku li ser rêzê daketî ye, nîşanker li ser hêmana duyem](../../en/widgets/shots/history-list.svg)

## Di nîşankirinê de

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.history import History
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label

#: Ask what to look for, offering what was looked for before.
FindDialog(Dialog):
    modal_width: 44
    modal_height: 12
    title: "Find"

    Label:
        x: 2
        y: 2
        width: 20
        text: "~T~ext to find"
        link: text

    InputLine:
        id: text
        x: 3
        y: 3
        anchors:
            right: 6

    History:
        link: text
        history_id: "find"
        y: 3
        width: 3
        anchors:
            right: 3
```

Bişkojk rasterast piştî rêza xwe tê û rêzê bi `link` nav dike. [Field](field.md)-ek sernavek, rêzek û ev bişkojk bi hev re ye: `history_id: "find"` li ser qadekê bes e.

## Di Python-ê de

<!-- shot: 48x14 -->
```python
from navml.history import HISTORY
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.history import History
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label


def example() -> Dialog:
    for earlier in ("TODO", "def render", "class Widget", "import asyncio"):
        HISTORY.add("find", earlier)          # newest first: "import asyncio" on top
    dialog = Dialog(title="Find", modal_width=44, modal_height=12)
    text = InputLine(parent=dialog, x=3, y=3, width=35, value="on_key")
    Label(parent=dialog, x=2, y=2, width=20, text="~T~ext to find", link=text)
    History(parent=dialog, x=38, y=3, width=3, link=text, history_id="find")
    return dialog
```

`HISTORY` embara ku hemû bişkojk bi kar tînin e: `add(id, text)` rêzekê dixe jorê (lîsteyek bîst rêzan digire, ya herî nû pêşî), `entries(id)` yekê paşve dixwîne, `remove` û `clear` ji bîr dikin. Lîsteya di wêneyê de bi `History.open()` hat daxistin, wek ku Down di rêzê de dike. Wê pêşî `on_key`-a rêzê bi xwe tomar kir, ji ber vê yekê lîste li ser hêmana duyem vedibe, ya berê.

Ji bo bîrxistina tiştê ku tê nivîsandin tiştekî din ne pêwîst e: pejirandina diyalogê her rêzeke bi dîrok tomar dike, û betalkirina wê tiştekî tomar nake. Ji bo ku tu bi xwe bikî, `button.record()` bang bike.

### Li şûna wê lîsteyeke sabît

Bişkojkeke ku `choices` jê re hatiye dayîn li şûna dîrokekê wan dadixe: lîsteyek ku bername dide, wek bikarhênerên ku pelek dikare ji wan re were dayîn. Ew tiştekî tomar nake, li ser hêmana ku rêz berê digire vedibe, û nivîsandin di wê de digere.

```python
from navml.widgets.dialog.history import History
from navml.widgets.dialog.input_line import InputLine

owner = InputLine(x=3, y=3, width=20, value="root")
users = History(x=23, y=3, width=3, link=owner, choices=["root", "daemon", "www-data", "nobody"])
```

## Taybetmendî

`History`, bişkojk:

| Taybetmendî | Pêşdanasîn | Çi ye |
|---|---|---|
| `link` | `None` | [InputLine](input-line.md)-a ku nivîsa wê bi bîr tîne û diguherîne. |
| `history_id` | `""` | Kîjan lîste; hemû bişkojkên ku heman id nav dikin wê parve dikin. |
| `choices` | `[]` | Lîsteyeke sabît ku li şûna dîrokê dadixe, dema ku ne vala be. |

`store` `HistoryStore`-a ku ew dixwîne ye, `HISTORY` heke bernameyek yeke din nede. `HistoryList`-a ku ew dadixe [ListViewer](list-viewer.md)-ek e ku li her aliyekî stûnekê ji rêzê firehtir e û heşt rêz bilind e, li gorî diyalogê tê birîn.

## Bûyer û bişkojk

| Bişkojk | Çi dike |
|---|---|
| Down di rêzê de, an tikandinek li ser `▐↓▌` | Rêzê tomar dike û lîsteyê dadixe |
| Enter, du tikandin | Hêmanê dixe rêzê, bi tevahî hilbijartî, da ku nivîsandin wê biguherîne |
| Esc | Lîsteyê digire; rêz wek xwe dimîne |
| Del | Hêmana di binê nîşankerê de ji bîr dike (tenê dîrokek) |
| Nivîsandin | Di lîsteyeke `choices` de digere: hêmana yekem a ku wiha dest pê dike |

## Binêre jî

- [`History` û `HistoryList` di referansa pirtûkxaneyê de](../../../reference/navml/widgets/dialog/history/history.md#history)
- [Field](field.md), [InputLine](input-line.md), [ListViewer](list-viewer.md)
- [Danegeh](../12-database.md)
