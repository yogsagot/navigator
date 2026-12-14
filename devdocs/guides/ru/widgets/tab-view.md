<!-- source: 3fe14bd186e9 -->
# TabView

Страницы за рядом вкладок, одна страница за раз: диалог, вмещающий несколько групп параметров. Каждый потомок --
страница, и его вкладка подписана `title` страницы. `TabPage` -- страница, которая ничем больше не является:
контейнер с заголовком, чьи элементы управления сохраняют id диалога.

![Диалог с тремя вкладками, показана страница General](../../en/widgets/shots/tab-view.svg)

## В разметке

```nml
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field
from navml.widgets.dialog.tab_page import TabPage
from navml.widgets.dialog.tab_view import TabView

#: Options, a page to a group.
OptionsDialog(Dialog):
    modal_width: 50
    modal_height: 13
    title: "Options"

    TabView:
        id: tabs
        y: 1
        height: 8
        anchors:
            left: 0
            right: 0
        tooltips: ["How it starts", "What it shows", "Where files go"]

        TabPage:
            id: general
            title: "General"

            CheckBoxes:
                id: startup
                x: 2
                y: 2
                height: 2
                anchors:
                    right: 2
                items: ["~R~estore the desktop", "~S~how the clock"]

        TabPage:
            id: display
            title: "Display"

        TabPage:
            id: paths
            title: "Paths"

            Field:
                id: temp
                x: 2
                y: 2
                anchors:
                    right: 2
                label_text: "~T~emporary"
                label_width: 11
```

Первая строка страницы -- базовая линия вкладок: располагайте элементы управления начиная с `y: 1` или ниже, как в
диалоге, первая строка которого -- рамка. Каждый id принадлежит диалогу, на какой бы странице он ни был
(`dialog.temp.value`).

## На Python

<!-- shot: 56x16 -->
```python
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.tab_page import TabPage
from navml.widgets.dialog.tab_view import TabView


def example() -> Dialog:
    dialog = Dialog(title="Options", modal_width=50, modal_height=13)
    tabs = TabView(parent=dialog, x=0, y=1, width=50, height=8)
    general = TabPage(parent=tabs, title="General")
    CheckBoxes(parent=general, x=2, y=2, width=44, height=2,
               items=["~R~estore the desktop", "~S~how the clock"], value=0b10)
    TabPage(parent=tabs, title="Display")
    TabPage(parent=tabs, title="Paths")
    return dialog
```

Страницей может быть любой виджет: собственный компонент со свойством `title` работает не хуже `TabPage`. Меняйте
страницы через `tabs.select(index)`, а не присваиванием `current`: `select` ещё и скрывает остальные и переносит
клавиатуру.

## Свойства

| Свойство | По умолчанию | Что это |
|---|---|---|
| `current` | `0` | Индекс показанной страницы. Меняйте его через `select()`. |
| `side` | `"top"` | `top`: вкладки в рамках над страницей; `left`: столбец вкладок рядом с ней; `simple`: голые надписи над линией. |
| `tooltips` | `[]` | Подсказка каждой вкладки, в соответствии со страницами. |
| `joins_frame` | `False` | Лежат ли концы полосы вкладок на рамке родителя, встречаясь с ней Т-образными стыками. |
| `TabPage.title` | `""` | Надпись на вкладке страницы. |

Свойства стиля: `border` (`single`) для вкладок и базовой линии; части `::tab`, `::selected`, `::arrow` и
`::current`.

| Метод | Что делает |
|---|---|
| `select(index)` | Показать только страницу *index* и передать ей клавиатуру |
| `pages` | Страницы, в порядке вкладок |
| `page_of(widget)` | Страница, на которой находится виджет |

## Клавиши

| Клавиша | Что делает |
|---|---|
| Ctrl+PgDn, Ctrl+PgUp | Следующая или предыдущая страница, откуда угодно на странице (также Ctrl+Tab, Ctrl+Shift+Tab) |
| PgDn, PgUp | То же, если их не забирает элемент управления, у которого клавиатура |
| Left, Right, Home, End | Когда клавиатура на полосе вкладок: другая вкладка |
| Tab | С полосы вкладок на страницу, туда, где клавиатура была на ней в последний раз |

Полоса вкладок идёт последней в порядке Tab диалога, после его кнопок. Щелчок по вкладке выбирает её; вкладки, которые
не помещаются, прокручиваются между `←` и `→`.

## См. также

- [`TabView` в справочнике по библиотеке](../../../reference/navml/widgets/dialog/tab_view/tab_view.md#tabview)
- [`TabPage` в справочнике по библиотеке](../../../reference/navml/widgets/dialog/tab_page/tab_page.md#tabpage)
- [TabStrip](tab-strip.md), [Dialog](dialog.md), [StackLayout](stack-layout.md)
