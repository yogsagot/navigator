<!-- source: 3fe14bd186e9 -->
# TabView

Сторінки за рядком вкладок, по одній сторінці на екрані: діалог, що містить кілька груп налаштувань. Кожен дочірній
віджет -- це сторінка, а її вкладка підписана `title` сторінки. `TabPage` -- сторінка, яка нічим більшим не є:
контейнер із заголовком, елементи керування якого зберігають id діалогу.

![Діалог із трьома вкладками, показано сторінку General](../../en/widgets/shots/tab-view.svg)

## У розмітці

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

Перший рядок сторінки -- базова лінія вкладок: розміщуйте її елементи керування від `y: 1` або нижче, як у діалозі,
перший рядок якого -- його рамка. Кожен id належить діалогу, хоч на якій сторінці він стоїть
(`dialog.temp.value`).

## У Python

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

Сторінкою може бути будь-який віджет: власний компонент із властивістю `title` працює так само, як `TabPage`.
Перемикайте сторінки через `tabs.select(index)`, ніколи не присвоюючи `current`: `select` ще й приховує інші та
переносить клавіатуру.

## Властивості

| Властивість | Типово | Що це |
|---|---|---|
| `current` | `0` | Індекс показаної сторінки. Змінюйте його через `select()`. |
| `side` | `"top"` | `top`: вкладки в рамках над сторінкою; `left`: стовпець вкладок поруч із нею; `simple`: прості надписи над лінією. |
| `tooltips` | `[]` | Підказка кожної вкладки, відповідно до сторінок. |
| `joins_frame` | `False` | Чи лежать кінці смуги на рамці батьківського віджета, сходячись із нею Т-подібними з'єднаннями. |
| `TabPage.title` | `""` | Надпис на вкладці сторінки. |

Властивості стилю: `border` (`single`) для вкладок і базової лінії; частини `::tab`, `::selected`, `::arrow` і
`::current`.

| Метод | Що робить |
|---|---|
| `select(index)` | Показати лише сторінку *index* і передати їй клавіатуру |
| `pages` | Сторінки в порядку вкладок |
| `page_of(widget)` | Сторінка, на якій розташований віджет |

## Клавіші

| Клавіша | Що робить |
|---|---|
| Ctrl+PgDn, Ctrl+PgUp | Наступна чи попередня сторінка, з будь-якого місця сторінки (також Ctrl+Tab, Ctrl+Shift+Tab) |
| PgDn, PgUp | Те саме, якщо їх не бере елемент керування, у якому клавіатура |
| Left, Right, Home, End | Коли клавіатура на смузі: інша вкладка |
| Tab | Зі смуги на сторінку, туди, де клавіатура була на ній востаннє |

Смуга стоїть останньою в порядку Tab діалогу, після його кнопок. Клацання на вкладці вибирає її; вкладки, що не
вміщаються, прокручуються між `←` і `→`.

## Див. також

- [`TabView` у довіднику бібліотеки](../../../reference/navml/widgets/dialog/tab_view/tab_view.md#tabview)
- [`TabPage` у довіднику бібліотеки](../../../reference/navml/widgets/dialog/tab_page/tab_page.md#tabpage)
- [TabStrip](tab-strip.md), [Dialog](dialog.md), [StackLayout](stack-layout.md)
