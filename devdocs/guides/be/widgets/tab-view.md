<!-- source: 3fe14bd186e9 -->
# TabView

Старонкі за радом укладак, адна старонка за раз: дыялог, які ўтрымлівае некалькі груп налад. Кожны даччыны віджэт — гэта старонка, і яе ўкладка падпісваецца `title` старонкі. `TabPage` — старонка, якая нічым больш не з'яўляецца: кантэйнер з загалоўкам, элементы кіравання якога захоўваюць id дыялога.

![Дыялог з трыма ўкладкамі, паказана старонка General](../../en/widgets/shots/tab-view.svg)

## У разметцы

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

Першы радок старонкі — базавая лінія ўкладак: размяшчайце яе элементы кіравання ад `y: 1` або ніжэй, як у дыялогу, першы радок якога — яго рамка. Кожны id належыць дыялогу, на якой бы старонцы ён ні быў (`dialog.temp.value`).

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

Старонкай можа быць любы віджэт: уласны кампанент з уласцівасцю `title` працуе гэтак жа добра, як `TabPage`. Мяняйце старонкі праз `tabs.select(index)`, ніколі не прысвойваючы `current`: `select` яшчэ хавае астатнія і перадае клавіятуру.

## Уласцівасці

| Уласцівасць | Па змаўчанні | Што гэта |
|---|---|---|
| `current` | `0` | Індэкс паказанай старонкі. Мяняйце яго праз `select()`. |
| `side` | `"top"` | `top`: укладкі ў рамках над старонкай; `left`: слупок укладак побач з ёй; `simple`: голыя подпісы над лініяй. |
| `tooltips` | `[]` | Падказка кожнай укладкі, у адпаведнасці са старонкамі. |
| `joins_frame` | `False` | Ці ляжаць канцы палоскі на рамцы бацькоўскага віджэта, злучаючыся з ёй Т-падобнымі сімваламі. |
| `TabPage.title` | `""` | Подпіс на ўкладцы старонкі. |

Уласцівасці стылю: `border` (`single`) для ўкладак і базавай лініі; часткі `::tab`, `::selected`, `::arrow` і `::current`.

| Метад | Што ён робіць |
|---|---|
| `select(index)` | Паказаць толькі старонку *index* і перадаць ёй клавіятуру |
| `pages` | Старонкі ў парадку ўкладак |
| `page_of(widget)` | Старонка, на якой знаходзіцца віджэт |

## Клавішы

| Клавіша | Што яна робіць |
|---|---|
| Ctrl+PgDn, Ctrl+PgUp | Наступная або папярэдняя старонка, з любога месца на старонцы (таксама Ctrl+Tab, Ctrl+Shift+Tab) |
| PgDn, PgUp | Тое ж самае, калі іх не забірае элемент кіравання, у якога клавіятура |
| Left, Right, Home, End | Калі клавіятура на палосцы: іншая ўкладка |
| Tab | З палоскі ў старонку, туды, дзе на ёй апошні раз была клавіятура |

Палоска ідзе апошняй у парадку Tab дыялога, пасля яго кнопак. Пстрычка па ўкладцы выбірае яе; укладкі, якія не змяшчаюцца, пракручваюцца паміж `←` і `→`.

## Глядзіце таксама

- [`TabView` у даведніку па бібліятэцы](../../../reference/navml/widgets/dialog/tab_view/tab_view.md#tabview)
- [`TabPage` у даведніку па бібліятэцы](../../../reference/navml/widgets/dialog/tab_page/tab_page.md#tabpage)
- [TabStrip](tab-strip.md), [Dialog](dialog.md), [StackLayout](stack-layout.md)
