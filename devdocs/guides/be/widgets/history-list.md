<!-- source: 712ab3f62a2c -->
# HistoryList

Спіс радкоў, уведзеных раней, які разгортвае над радком уводу кнопка `▐↓▌` побач з ім: `THistory` і
`THistoryWindow` з Turbo Vision. Вы размяшчаеце кнопку, `History`; спіс, `HistoryList`, — гэта тое, што яна
адкрывае. Усе кнопкі з аднолькавым `history_id` дзеляць адзін спіс, які захоўваецца ў базе даных паміж сеансамі.

![Дыялог «Find» з гісторыяй, разгорнутай над радком, курсор на другім запісе](../../en/widgets/shots/history-list.svg)

## У разметцы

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

Кнопка ідзе адразу пасля свайго радка і называе радок праз `link`. [Field](field.md) — гэта подпіс, радок і гэтая
кнопка разам: `history_id: "find"` у поля — усё, што трэба.

## У Python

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

`HISTORY` — сховішча, якім карыстаецца кожная кнопка: `add(id, text)` кладзе радок наверх (спіс захоўвае дваццаць,
найноўшыя першымі), `entries(id)` чытае адзін спіс назад, `remove` і `clear` забываюць. Спіс на малюнку разгорнуты
праз `History.open()`, як гэта робіць Down у радку. Спачатку ён запісаў уласны тэкст радка, `on_key`, таму спіс
адкрываецца на другім запісе, на папярэднім.

Каб запомніць уведзенае, больш нічога рабіць не трэба: прыняцце дыялогу запісвае кожны радок з гісторыяй, а
скасаванне не запісвае нічога. Выклічце `button.record()`, каб зрабіць гэта самому.

### Замест гэтага — фіксаваны спіс

Кнопка, якой дадзены `choices`, разгортвае іх замест гісторыі: спіс, які перадае праграма, напрыклад карыстальнікі,
якім можна аддаць файл. Яна нічога не запісвае, адкрываецца на запісе, які ўжо ёсць у радку, а ўвод тэксту шукае
ў ім.

```python
from navml.widgets.dialog.history import History
from navml.widgets.dialog.input_line import InputLine

owner = InputLine(x=3, y=3, width=20, value="root")
users = History(x=23, y=3, width=3, link=owner, choices=["root", "daemon", "www-data", "nobody"])
```

## Уласцівасці

`History`, кнопка:

| Уласцівасць | Па змаўчанні | Што гэта |
|---|---|---|
| `link` | `None` | [InputLine](input-line.md), тэкст якога яна запамінае і замяняе. |
| `history_id` | `""` | Які спіс; кожная кнопка з тым жа ідэнтыфікатарам дзеліць яго. |
| `choices` | `[]` | Фіксаваны спіс, які разгортваецца замест гісторыі, калі ён не пусты. |

`store` — гэта `HistoryStore`, які яна чытае, `HISTORY`, калі праграма не перадасць іншы. `HistoryList`, які яна
разгортвае, — гэта [ListViewer](list-viewer.md), на адзін слупок шырэйшы за радок з кожнага боку і вышынёй у восем
радкоў, абрэзаны па межах дыялогу.

## Падзеі і клавішы

| Клавіша | Што яна робіць |
|---|---|
| Down у радку або пстрычка па `▐↓▌` | Запісвае радок і разгортвае спіс |
| Enter, падвойная пстрычка | Ставіць запіс у радок, вылучаны цалкам, каб увод тэксту замяніў яго |
| Esc | Закрывае спіс; радок застаецца як быў |
| Del | Забывае запіс пад курсорам (толькі ў гісторыі) |
| Увод тэксту | Шукае ў спісе `choices`: першы запіс, які так пачынаецца |

## Глядзіце таксама

- [`History` і `HistoryList` у даведніку па бібліятэцы](../../../reference/navml/widgets/dialog/history/history.md#history)
- [Field](field.md), [InputLine](input-line.md), [ListViewer](list-viewer.md)
- [База даных](../12-database.md)
