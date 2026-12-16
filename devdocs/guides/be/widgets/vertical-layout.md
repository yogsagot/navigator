<!-- source: 61af99a2ba22 -->
# VerticalLayout

Даччыныя віджэты адзін пад адным, зверху ўніз, кожны шырынёй з кампаноўку. Кампаноўка сама вылічае вышыню кожнага даччынага віджэта, таму яны не атрымліваюць `y`, `height` або `anchors`: кожны просіць месца падказкамі стылю `basis` і `grow`. Кампаноўка сама нічога не малюе.

![Слупок радкоў уводу з подпісамі і радом кнопак унізе](../../en/widgets/shots/vertical-layout.svg)

## У разметцы

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label
from navml.widgets.layout.horizontal_layout import HorizontalLayout
from navml.widgets.layout.vertical_layout import VerticalLayout

#: A column of captions and lines, then a row of buttons kept at the foot.
ConnectDialog(Dialog):
    modal_width: 40
    modal_height: 12
    title: "Connect"
    buttons: "none"

    VerticalLayout:
        x: 2
        y: 1
        anchors:
            right: 2
            bottom: 1

        Label:
            text: "~H~ost"
            link: host
            style:
                basis: 1
                grow: 0

        InputLine:
            id: host
            style:
                basis: 1
                grow: 0

        Label:
            text: "~U~ser"
            link: user
            style:
                basis: 1
                grow: 0

        InputLine:
            id: user
            style:
                basis: 1
                grow: 0

        #: Nothing in it: it takes the rows left over.
        Label:

        HorizontalLayout:
            spacing: 2
            justify: "center"
            style:
                basis: 2
                grow: 0

            Button:
                text: "~C~onnect"
                default: True
                style:
                    basis: 12
                    grow: 0

            Button:
                text: "Cancel"
                style:
                    basis: 10
                    grow: 0
```

Кожны даччыны віджэт мае фіксаваны `basis` і `grow: 0`, акрамя пустога подпісу, які займае астатняе: зрабіце дыялог вышэйшым, і кнопкі застануцца ўнізе. Кампаноўка ўнутры кампаноўкі — гэта спосаб будаваць скрынку з радкоў і слупкоў.

## У Python

<!-- shot: 46x14 -->
```python
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label
from navml.widgets.layout.horizontal_layout import HorizontalLayout
from navml.widgets.layout.vertical_layout import VerticalLayout

FIXED = {"basis": 1, "grow": 0}


def example() -> Dialog:
    dialog = Dialog(title="Connect", modal_width=40, modal_height=12, buttons="none")
    column = VerticalLayout(parent=dialog, x=2, y=1, width=36, height=9)
    for caption, value in (("~H~ost", "example.org"), ("~U~ser", "guest")):
        line = InputLine(value=value, inline_style=FIXED)
        Label(parent=column, text=caption, link=line, inline_style=FIXED)
        column.add(line)
    Label(parent=column)                                      # grows: the rest
    buttons = HorizontalLayout(parent=column, spacing=2, justify="center",
                               inline_style={"basis": 2, "grow": 0})
    Button("~C~onnect", parent=buttons, default=True, inline_style={"basis": 12, "grow": 0})
    Button("Cancel", parent=buttons, inline_style={"basis": 10, "grow": 0})
    return dialog
```

## Уласцівасці

| Уласцівасць | Па змаўчанні | Што гэта |
|---|---|---|
| `spacing` | `0` | Пустыя радкі паміж двума бачнымі даччынымі віджэтамі. |
| `justify` | `"start"` | `start`, `center` або `end`: дзе стаяць даччыныя віджэты, калі ніводзін з іх не расце і яны не запаўняюць слупок. |

Кожны даччыны віджэт нясе дзве падказкі стылю, якія чытае кампаноўка:

| Падказка | Па змаўчанні | Што гэта |
|---|---|---|
| `basis` | `0` | Радкі, якія просіць даччыны віджэт; выдзяляюцца першымі, па парадку. |
| `grow` | `1` | Яго вага ў тым, што застаецца пасля выдзялення ўсіх `basis`; `0` пакідае яго памерам з `basis`. |

Схаваны даччыны віджэт не атрымлівае ні месца, ні прамежку, так што яго хаванне закрывае прагал. Даччыны віджэт, якому не засталося радкоў, сціскаецца да нуля, а не выцясняе папярэднія.

## Глядзіце таксама

- [`VerticalLayout` у даведніку па бібліятэцы](../../../reference/navml/widgets/layout/vertical_layout/vertical_layout.md#verticallayout)
- [HorizontalLayout](horizontal-layout.md), [GridLayout](grid-layout.md), [DockLayout](dock-layout.md), [StackLayout](stack-layout.md)
- [Дыялогі і элементы кіравання](../09-dialogs-and-controls.md#кампаноўкі)
