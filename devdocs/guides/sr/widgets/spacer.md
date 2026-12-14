<!-- source: 150e2eb92d86 -->
# Spacer

Празан простор: виџет који своју површину испуњава својом позадином и ничим другим. У распореду заузима преостали
простор и размиче своје суседе. Овде држи *Help* на левој страни реда дугмади, а *OK* и *Cancel* на десној.

![Дијалог чија су дугмад размакнута: Help лево, OK и Cancel десно](../../en/widgets/shots/spacer.svg)

## У означавању

Дугмад траже своју ширину (`basis`) и никакав удео у остатку (`grow: 0`); размакница не каже ништа, па расте.

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.layout.horizontal_layout import HorizontalLayout
from navml.widgets.spacer import Spacer

#: Buttons of its own, apart.
SaveDialog(Dialog):
    modal_width: 50
    modal_height: 8
    title: "Save"
    buttons: "none"

    StaticText:
        x: 2
        y: 2
        width: 46
        text: "Save the changes to readme.txt?"

    HorizontalLayout:
        x: 2
        y: 4
        width: 46
        height: 2
        spacing: 1

        Button:
            text: "~H~elp"
            style:
                basis: 10
                grow: 0
        Spacer:
        Button:
            text: "~O~K"
            default: True
            style:
                basis: 10
                grow: 0
        Button:
            text: "~C~ancel"
            style:
                basis: 10
                grow: 0
```

## У Python-у

<!-- shot: 56x10 -->
```python
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.layout.horizontal_layout import HorizontalLayout
from navml.widgets.spacer import Spacer


def example() -> Dialog:
    dialog = Dialog(title="Save", buttons="none", modal_width=50, modal_height=8)
    StaticText(parent=dialog, x=2, y=2, width=46, text="Save the changes to readme.txt?")
    row = HorizontalLayout(parent=dialog, x=2, y=4, width=46, height=2, spacing=1)
    for caption in ("~H~elp", None, "~O~K", "~C~ancel"):
        if caption is None:
            Spacer(parent=row)                       # grows: the room between
        else:
            button = Button(caption, parent=row, default=caption == "~O~K")
            button.merge_style({"basis": 10, "grow": 0})
    return dialog
```

## Својства

Нема сопствених. Исцртава се позадином свог разрешеног стила, па га правило табеле стилова или `inline_style` могу
обојити; у распореду прихвата наговештаје `basis` и `grow` као свако дете (`grow` је 1, осим ако није другачије
наведено).

`Spacer` је написан само у Python-у: обична поткласа класе `Widget` са методом `render`, без половине у означавању.
То је најмањи пример компоненте која је само Python.

## Видети такође

- [`Spacer` у референтном приручнику библиотеке](../../../reference/navml/widgets/spacer/spacer.md#spacer)
- [HorizontalLayout](horizontal-layout.md), [VerticalLayout](vertical-layout.md), [ButtonRow](button-row.md)
- [Компоненте](../08-components.md)
