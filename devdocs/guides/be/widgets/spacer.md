<!-- source: 150e2eb92d86 -->
# Spacer

Пустое месца: віджэт, які запаўняе сваю вобласць сваім фонам і нічым больш. У кампаноўцы ён займае месца, якое
засталося, расштурхоўваючы суседзяў. Тут ён трымае *Help* злева ў радзе кнопак, а *OK* і *Cancel* — справа.

![Дыялог, кнопкі якога стаяць асобна: Help злева, OK і Cancel справа](../../en/widgets/shots/spacer.svg)

## У разметцы

Кнопкі просяць сваю шырыню (`basis`) і ніякай долі астатняга (`grow: 0`); запаўняльнік нічога не кажа, таму ён
расце.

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

## У Python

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

## Уласцівасці

Уласных няма. Ён малюецца фонам свайго выніковага стылю, таму правіла табліцы стыляў або `inline_style` могуць
афарбаваць яго; у кампаноўцы ён прымае падказкі `basis` і `grow`, як любы даччыны віджэт (`grow` роўнае 1, калі не
сказана іначай).

`Spacer` напісаны толькі на Python: звычайны падклас `Widget` з `render`, без паловы на разметцы. Гэта найменшы
прыклад кампанента, які складаецца толькі з Python.

## Глядзіце таксама

- [`Spacer` у даведніку па бібліятэцы](../../../reference/navml/widgets/spacer/spacer.md#spacer)
- [HorizontalLayout](horizontal-layout.md), [VerticalLayout](vertical-layout.md), [ButtonRow](button-row.md)
- [Кампаненты](../08-components.md)
