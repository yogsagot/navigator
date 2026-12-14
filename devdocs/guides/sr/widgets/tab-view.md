<!-- source: 3fe14bd186e9 -->
# TabView

Странице иза реда језичака, од којих се приказује једна по једна: дијалог који садржи више група подешавања. Свако
дете је страница, а његов језичак носи натпис из `title` странице. `TabPage` је страница која није ништа више од
тога: насловљен контејнер чије контроле задржавају id-ове дијалога.

![Дијалог са три језичка, приказана је страница General](../../en/widgets/shots/tab-view.svg)

## У означавању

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

Први ред странице је основна линија језичака: распоредите њене контроле од `y: 1` или ниже, као у дијалогу чији је
први ред његов оквир. Сваки id припада дијалогу, на којој год страници био (`dialog.temp.value`).

## У Python-у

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

Било који виџет може бити страница: сопствена компонента са својством `title` ради једнако добро као `TabPage`.
Странице мењајте са `tabs.select(index)`, никада додељивањем `current`: `select` уједно сакрива остале и премешта
тастатуру.

## Својства

| Својство | Подразумевано | Шта је |
|---|---|---|
| `current` | `0` | Индекс приказане странице. Мењајте га са `select()`. |
| `side` | `"top"` | `top`: уоквирени језичци изнад странице; `left`: колона језичака поред ње; `simple`: голи натписи изнад линије. |
| `tooltips` | `[]` | Савет сваког језичка, упоредо са страницама. |
| `joins_frame` | `False` | Да ли крајеви траке леже на оквиру родитеља, спајајући се с њим у тачкама облика T. |
| `TabPage.title` | `""` | Натпис на језичку странице. |

Својства стила: `border` (`single`) за језичке и основну линију; делови `::tab`, `::selected`, `::arrow` и
`::current`.

| Метода | Шта ради |
|---|---|
| `select(index)` | Приказује само страницу *index* и даје јој тастатуру |
| `pages` | Странице, редом језичака |
| `page_of(widget)` | Страница на којој је виџет |

## Тастери

| Тастер | Шта ради |
|---|---|
| Ctrl+PgDn, Ctrl+PgUp | Следећа или претходна страница, са било ког места на страници (такође Ctrl+Tab, Ctrl+Shift+Tab) |
| PgDn, PgUp | Исто, осим ако их прихвата контрола која има тастатуру |
| Left, Right, Home, End | Док је тастатура на траци: други језичак |
| Tab | Са траке у страницу, тамо где је тастатура последњи пут била на њој |

Трака долази последња у редоследу Tab-а у дијалогу, после његове дугмади. Клик на језичак га бира; језичци који не
стају померају се између `←` и `→`.

## Видети такође

- [`TabView` у референтном приручнику библиотеке](../../../reference/navml/widgets/dialog/tab_view/tab_view.md#tabview)
- [`TabPage` у референтном приручнику библиотеке](../../../reference/navml/widgets/dialog/tab_page/tab_page.md#tabpage)
- [TabStrip](tab-strip.md), [Dialog](dialog.md), [StackLayout](stack-layout.md)
