<!-- source: 712ab3f62a2c -->
# HistoryList

Списъкът на въведените по-рано редове, разгънат над поле за въвеждане от бутона `▐↓▌` до него: `THistory` и
`THistoryWindow` на Turbo Vision. Вие поставяте бутона, `History`; списъкът, `HistoryList`, е това, което той отваря.
Всички бутони, които назовават един и същ `history_id`, споделят един списък, пазен в базата данни между сесиите.

![Диалогов прозорец „Find“ с историята си, разгъната над реда, и курсор на втория запис](../../en/widgets/shots/history-list.svg)

## В маркирането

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

Бутонът стои непосредствено след своя ред и го назовава с `link`. [Field](field.md) е надпис, ред и този бутон в
едно: `history_id: "find"` в поле е всичко, което е нужно.

## В Python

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

`HISTORY` е хранилището, което използва всеки бутон: `add(id, text)` слага ред най-отгоре (списъкът пази двадесет,
най-новите първи), `entries(id)` прочита един списък, а `remove` и `clear` забравят. Списъкът на изображението е
разгънат от `History.open()`, както прави Down в реда. Той първо е записал собствения `on_key` на реда, затова
списъкът се отваря на втория запис, предишния.

Не е нужно да се прави нищо повече, за да се запомни въведеното: приемането на диалоговия прозорец записва всеки ред
с история, а отказването му не записва нищо. Извикайте `button.record()`, за да го направите сами.

### Вместо това фиксиран списък

Бутон, на който е зададено `choices`, разгъва тях вместо история: списък, който програмата подава, например
потребителите, на които може да се даде файл. Той не записва нищо, отваря се на записа, който редът вече съдържа, а
въвеждането на текст търси в него.

```python
from navml.widgets.dialog.history import History
from navml.widgets.dialog.input_line import InputLine

owner = InputLine(x=3, y=3, width=20, value="root")
users = History(x=23, y=3, width=3, link=owner, choices=["root", "daemon", "www-data", "nobody"])
```

## Свойства

`History`, бутонът:

| Свойство | По подразбиране | Какво е |
|---|---|---|
| `link` | `None` | [InputLine](input-line.md), чийто текст той запомня и заменя. |
| `history_id` | `""` | Кой списък; всички бутони, които назовават един и същ идентификатор, го споделят. |
| `choices` | `[]` | Фиксиран списък, който да се разгъне вместо историята, когато не е празен. |

`store` е `HistoryStore`, от който той чете, `HISTORY`, освен ако програмата не подаде друг. `HistoryList`, който
той разгъва, е [ListViewer](list-viewer.md), с една колона по-широк от реда от всяка страна и висок осем реда,
отрязан до диалоговия прозорец.

## Събития и клавиши

| Клавиш | Какво прави |
|---|---|
| Down в реда или щракване върху `▐↓▌` | Записва реда и разгъва списъка |
| Enter, двойно щракване | Слага записа в реда, маркиран изцяло, така че въвеждането на текст го заменя |
| Esc | Затваря списъка; редът остава какъвто е бил |
| Del | Забравя записа под курсора (само в история) |
| Въвеждане на текст | Търси в списък `choices`: първият запис, който започва така |

## Вижте също

- [`History` и `HistoryList` в справочника на библиотеката](../../../reference/navml/widgets/dialog/history/history.md#history)
- [Field](field.md), [InputLine](input-line.md), [ListViewer](list-viewer.md)
- [База данни](../12-database.md)
