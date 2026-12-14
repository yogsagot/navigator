<!-- source: 712ab3f62a2c -->
# HistoryList

Список рядків, введених раніше, який розгортається над рядком введення кнопкою `▐↓▌` поруч із ним: `THistory` і
`THistoryWindow` із Turbo Vision. Ви розміщуєте кнопку, `History`; список, `HistoryList`, -- це те, що вона
відкриває. Усі кнопки, що називають однаковий `history_id`, мають один спільний список, який зберігається в базі
даних між сеансами.

![Діалог «Find» з історією, розгорнутою над рядком, курсор на другому записі](../../en/widgets/shots/history-list.svg)

## У розмітці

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

Кнопка йде одразу після свого рядка й називає рядок через `link`. [Field](field.md) -- це надпис, рядок і ця кнопка
разом: для поля досить написати `history_id: "find"`.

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

`HISTORY` -- це сховище, яким користується кожна кнопка: `add(id, text)` кладе рядок нагору (список зберігає
двадцять, найновіші першими), `entries(id)` читає їх назад, `remove` і `clear` забувають. Список на зображенні
розгорнуто через `History.open()`, як це робить Down у рядку. Спершу він записав власний `on_key` рядка, тож список
відкривається на другому записі, на попередньому.

Щоб запам'ятати введене, більше нічого робити не треба: прийняття діалогу записує кожен рядок з історією, а
скасування не записує нічого. Щоб зробити це самостійно, викличте `button.record()`.

### Натомість фіксований список

Кнопка, якій дано `choices`, розгортає їх замість історії: список, який передає програма, наприклад користувачів,
яким можна передати файл. Вона нічого не записує, відкривається на записі, який уже є в рядку, а введення тексту
шукає в ньому.

```python
from navml.widgets.dialog.history import History
from navml.widgets.dialog.input_line import InputLine

owner = InputLine(x=3, y=3, width=20, value="root")
users = History(x=23, y=3, width=3, link=owner, choices=["root", "daemon", "www-data", "nobody"])
```

## Властивості

`History`, кнопка:

| Властивість | Типово | Що це |
|---|---|---|
| `link` | `None` | [InputLine](input-line.md), текст якого вона запам'ятовує й замінює. |
| `history_id` | `""` | Який список; усі кнопки, що називають однаковий ідентифікатор, мають його спільним. |
| `choices` | `[]` | Фіксований список, який розгортається замість історії, якщо він не порожній. |

`store` -- це `HistoryStore`, з якого вона читає, `HISTORY`, якщо програма не передасть інший. `HistoryList`, який
вона розгортає, -- це [ListViewer](list-viewer.md), на стовпець ширший за рядок з кожного боку й заввишки вісім
рядків, обрізаний межами діалогу.

## Події та клавіші

| Клавіша | Що робить |
|---|---|
| Down у рядку або клацання на `▐↓▌` | Записує рядок і розгортає список |
| Enter, подвійне клацання | Ставить запис у рядок, виділений цілком, тож введення тексту його замінює |
| Esc | Закриває список; рядок лишається таким, як був |
| Del | Забуває запис під курсором (лише в історії) |
| Введення тексту | Шукає в списку `choices`: перший запис, що так починається |

## Див. також

- [`History` і `HistoryList` у довіднику бібліотеки](../../../reference/navml/widgets/dialog/history/history.md#history)
- [Field](field.md), [InputLine](input-line.md), [ListViewer](list-viewer.md)
- [База даних](../12-database.md)
