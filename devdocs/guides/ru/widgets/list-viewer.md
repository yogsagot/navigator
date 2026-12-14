<!-- source: 5b7e60cc24ee -->
# ListViewer

Прокручиваемый список с курсором в собственной рамке: `TListViewer` Turbo Vision. Он сам рисует свои строки, поэтому
строка -- любое значение, но никогда не виджет; полоса прокрутки появляется на правой стороне рамки, как только список
становится длиннее своих строк. [TreeView](tree-view.md), [FileList](file-list.md) и [HistoryList](history-list.md) --
списки такого рода.

![Список цветовых схем в диалоге, курсор на "nord"](../../en/widgets/shots/list-viewer.svg)

## В разметке

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.list_viewer import ListViewer

#: Pick a colour scheme.
SchemeDialog(Dialog):
    modal_width: 36
    modal_height: 14
    title: "Colour scheme"

    Label:
        x: 2
        y: 2
        width: 20
        text: "~S~chemes"
        link: schemes

    ListViewer:
        id: schemes
        framed: False
        x: 3
        y: 3
        height: 6
        anchors:
            right: 3
        items: ["default", "dark", "norton", "nord", "gruvbox", "paper", "phosphor", "sepia"]
```

В диалоге список обходится без собственной рамки (`framed: False`), как было в DOS Navigator: рамки диалога
достаточно, а полоса прокрутки занимает последний столбец. `items` и `cursor` задаются начальным значением, но не
привязываются: список сам двигает курсор, а список, чтобы считаться изменённым, заменяют, а не меняют на месте
(`schemes.items = [*schemes.items, "ember"]`).

## На Python

<!-- shot: 42x16 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.list_viewer import ListViewer

SCHEMES = ["default", "dark", "norton", "nord", "gruvbox", "paper", "phosphor", "sepia"]


def example() -> Dialog:
    dialog = Dialog(title="Colour scheme", modal_width=36, modal_height=14)
    schemes = ListViewer(parent=dialog, x=3, y=3, width=30, height=6, framed=False, items=SCHEMES, cursor=3)
    Label(parent=dialog, x=2, y=2, width=20, text="~S~chemes", link=schemes)
    schemes.focus()
    return dialog
```

`selected` -- элемент под курсором (`schemes.selected == "nord"`) или `None` в пустом списке.

Что говорит строка, надписи на рамке и что означает Enter -- это методы для переопределения:

```python
from typing import Any

from navml.widgets.dialog.list_viewer import ListViewer


class SchemeList(ListViewer):
    def row_text(self, index: int, item: Any) -> str:
        return f" {index + 1}. {item}"       # str(item) by default

    def title_text(self) -> str:
        return "Schemes"                     # written into the top frame

    def footer_text(self) -> str:
        return f"{len(self.items)} schemes"  # written into the bottom frame

    async def choose(self) -> bool:
        """Enter, or a double click on a row: close the dialog with it."""
        self.parent.close(self.selected)
        return True
```

## Свойства

| Свойство | По умолчанию | Что это |
|---|---|---|
| `items` | `[]` | Что показывается в списке. Задаётся начальным значением, не привязывается; чтобы изменить, замените его. |
| `cursor` | `0` | Строка, на которой стоит курсор. Задаётся начальным значением, не привязывается. |
| `scroll` | `0` | Первая показанная строка; она сама следует за курсором. |
| `header` | `0` | Строки, оставляемые под верхней рамкой для заголовков столбцов. |
| `framed` | `True` | Рисует ли список собственную рамку; без неё полоса прокрутки занимает последний столбец. |
| `tooltips` | `[]` | Подсказка для каждого элемента, в порядке элементов. |
| `page_keys` | `True` | Листают ли список PgUp и PgDn; если нет, они передаются наружу (виду со вкладками). |
| `error` | `None` | Сообщение, показываемое вместо строк. |

Строка курсора видна, только пока у списка клавиатура.

## Клавиши

| Клавиша | Что делает |
|---|---|
| Up, Down | Предыдущая или следующая строка |
| PgUp, PgDn | На страницу вверх или вниз |
| Home, End | Первая или последняя строка |
| Enter | `choose()`: ничего, пока подкласс не скажет иначе |

Щелчок перемещает курсор, а удерживаемая кнопка тянет его, прокручивая за краями; двойной щелчок -- `choose()`;
колесо прокручивает на три строки.

## См. также

- [`ListViewer` в справочнике по библиотеке](../../../reference/navml/widgets/dialog/list_viewer/list_viewer.md#listviewer)
- [TreeView](tree-view.md), [FileList](file-list.md), [HistoryList](history-list.md), [ScrollBar](scroll-bar.md)
- [Диалоги и элементы управления](../09-dialogs-and-controls.md)
