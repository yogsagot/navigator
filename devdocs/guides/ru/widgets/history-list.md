<!-- source: 712ab3f62a2c -->
# HistoryList

Список ранее введённых строк, раскрываемый над строкой ввода кнопкой `▐↓▌` рядом с ней: `THistory` и
`THistoryWindow` из Turbo Vision. Вы размещаете кнопку, `History`; список, `HistoryList`, -- то, что она открывает.
Все кнопки с одним и тем же `history_id` делят один список, который хранится в базе данных между сеансами.

![Диалог «Поиск» с историей, раскрытой над строкой, курсор на втором элементе](../../en/widgets/shots/history-list.svg)

## В разметке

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

Кнопка ставится сразу после своей строки и называет строку через `link`. [Field](field.md) -- это надпись, строка и
эта кнопка в одном: `history_id: "find"` у поля -- всё, что нужно.

## На Python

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

`HISTORY` -- хранилище, которым пользуется каждая кнопка: `add(id, text)` кладёт строку наверх (список хранит
двадцать, новые первыми), `entries(id)` читает его обратно, `remove` и `clear` забывают. Список на картинке раскрыт
вызовом `History.open()`, как это делает Down в строке. Сначала он запомнил собственное `on_key` строки, поэтому
список открывается на втором элементе, предыдущем.

Чтобы запоминать введённое, больше ничего делать не нужно: принятие диалога запоминает каждую строку с историей, а
отмена не запоминает ничего. Вызовите `button.record()`, чтобы сделать это самому.

### Фиксированный список вместо истории

Кнопка, которой задан `choices`, раскрывает его вместо истории: список, который передаёт программа, например
пользователей, которым можно отдать файл. Она ничего не запоминает, открывается на элементе, который уже стоит в
строке, а ввод текста ищет по нему.

```python
from navml.widgets.dialog.history import History
from navml.widgets.dialog.input_line import InputLine

owner = InputLine(x=3, y=3, width=20, value="root")
users = History(x=23, y=3, width=3, link=owner, choices=["root", "daemon", "www-data", "nobody"])
```

## Свойства

`History`, кнопка:

| Свойство | По умолчанию | Что это |
|---|---|---|
| `link` | `None` | [InputLine](input-line.md), чей текст она запоминает и заменяет. |
| `history_id` | `""` | Какой список; все кнопки с одним id делят его. |
| `choices` | `[]` | Фиксированный список, раскрываемый вместо истории, если он не пуст. |

`store` -- это `HistoryStore`, из которого она читает, `HISTORY`, если программа не передаст другое. Раскрываемый ею
`HistoryList` -- это [ListViewer](list-viewer.md) на столбец шире строки с каждой стороны и высотой в восемь строк,
обрезанный по диалогу.

## События и клавиши

| Клавиша | Что делает |
|---|---|
| Down в строке или щелчок по `▐↓▌` | Запоминает строку и раскрывает список |
| Enter, двойной щелчок | Помещает элемент в строку, выделенным целиком, так что ввод текста его заменяет |
| Esc | Закрывает список; строка остаётся как была |
| Del | Забывает элемент под курсором (только в истории) |
| Ввод текста | Поиск по списку `choices`: первый элемент, который так начинается |

## См. также

- [`History` и `HistoryList` в справочнике по библиотеке](../../../reference/navml/widgets/dialog/history/history.md#history)
- [Field](field.md), [InputLine](input-line.md), [ListViewer](list-viewer.md)
- [База данных](../12-database.md)
