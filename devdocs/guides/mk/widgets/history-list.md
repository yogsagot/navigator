<!-- source: 712ab3f62a2c -->
# HistoryList

Листата на претходно внесени редови, спуштена над линијата за внес со копчето `▐↓▌` до неа: `THistory` и `THistoryWindow` од Turbo Vision. Вие го поставувате копчето, `History`; листата, `HistoryList`, е она што тоа го отвора. Сите копчиња што го именуваат истиот `history_id` делат една листа, чувана во базата на податоци меѓу сесиите.

![Дијалог „Find“ со спуштена историја над линијата, курсорот на втората ставка](../../en/widgets/shots/history-list.svg)

## Во јазикот за означување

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

Копчето оди веднаш по својата линија и ја именува линијата со `link`. [Field](field.md) е натпис, линија и ова копче во едно: `history_id: "find"` на поле е сè што е потребно.

## Во Python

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

`HISTORY` е складот што го користи секое копче: `add(id, text)` става ред на врвот (листата чува дваесет, најновите први), `entries(id)` чита една назад, `remove` и `clear` заборават. Листата на сликата ја спуштил `History.open()`, како што прави Down во линијата. Тој прво го запишал сопствениот `on_key` на линијата, па листата се отвора на втората ставка, онаа пред тоа.

Ништо повеќе не треба да се направи за да се запомни она што е внесено: прифаќањето на дијалогот го запишува секој ред што има историја, а откажувањето не запишува ништо. Повикајте `button.record()` за да го направите тоа сами.

### Наместо тоа, фиксна листа

Копче на кое му се дадени `choices` ги спушта нив наместо историја: листа што ја предава програмата, како корисниците на кои може да им се даде датотека. Таа не запишува ништо, се отвора на ставката што линијата веќе ја содржи, а со пишување се пребарува.

```python
from navml.widgets.dialog.history import History
from navml.widgets.dialog.input_line import InputLine

owner = InputLine(x=3, y=3, width=20, value="root")
users = History(x=23, y=3, width=3, link=owner, choices=["root", "daemon", "www-data", "nobody"])
```

## Својства

`History`, копчето:

| Својство | Основно | Што е |
|---|---|---|
| `link` | `None` | [InputLine](input-line.md) чиј текст го запомнува и заменува. |
| `history_id` | `""` | Која листа; сите копчиња што го именуваат истиот идентификатор ја делат. |
| `choices` | `[]` | Фиксна листа што се спушта наместо историјата, кога не е празна. |

`store` е `HistoryStore` што го чита, `HISTORY`, освен ако програмата не предаде друг. `HistoryList` што го спушта е [ListViewer](list-viewer.md) една колона пошироко од линијата од секоја страна и осум реда високо, отсечено до дијалогот.

## Настани и тастери

| Тастер | Што прави |
|---|---|
| Down во линијата, или клик на `▐↓▌` | Го запишува редот и ја спушта листата |
| Enter, двоен клик | Ја става ставката во линијата, цела избрана, па пишувањето ја заменува |
| Esc | Ја затвора листата; линијата останува каква што била |
| Del | Ја заборава ставката под курсорот (само кај историја) |
| Пишување | Пребарува листа `choices`: првата ставка што почнува така |

## Видете исто така

- [`History` и `HistoryList` во референцата за библиотеката](../../../reference/navml/widgets/dialog/history/history.md#history)
- [Field](field.md), [InputLine](input-line.md), [ListViewer](list-viewer.md)
- [Базата на податоци](../12-database.md)
