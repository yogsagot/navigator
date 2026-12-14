<!-- source: 150e2eb92d86 -->
# Spacer

Boş yer: öz sahəsini fonu ilə doldurub başqa heç nə etməyən vidcet. Yerləşmədə qalan yeri tutur və qonşularını
bir-birindən aralayır. Burada o, düymələr sırasında *Help*-i solda, *OK* və *Cancel*-ı isə sağda saxlayır.

![Düymələri aralı duran dialoq: Help solda, OK və Cancel sağda](../../en/widgets/shots/spacer.svg)

## Nişanlamada

Düymələr öz enini (`basis`) istəyir və qalandan pay istəmir (`grow: 0`); spacer heç nə demir, ona görə də böyüyür.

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

## Python-da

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

## Xassələr

Özünün heç biri yoxdur. O, həll olunmuş üslubunun fonunda çəkilir, ona görə də üslub cədvəlinin qaydası və ya
`inline_style` onu rəngləyə bilər; yerləşmədə istənilən uşaq elementin aldığı `basis` və `grow` ipuclarını alır
(başqa cür deməsə, `grow` 1-dir).

`Spacer` yalnız Python-da yazılıb: `render`-i olan adi `Widget` alt sinfi, nişanlama yarısı yoxdur. Bu, yalnız
Python olan komponentin ən kiçik nümunəsidir.

## Həmçinin baxın

- [`Spacer` kitabxana arayışında](../../../reference/navml/widgets/spacer/spacer.md#spacer)
- [HorizontalLayout](horizontal-layout.md), [VerticalLayout](vertical-layout.md), [ButtonRow](button-row.md)
- [Komponentlər](../08-components.md)
