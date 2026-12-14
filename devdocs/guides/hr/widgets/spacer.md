<!-- source: 150e2eb92d86 -->
# Spacer

Prazan prostor: widget koji svoje područje ispunjava svojom pozadinom i ničim drugim. U rasporedu zauzima preostali prostor i razmiče susjede. Ovdje drži *Help* na lijevoj strani retka gumba, a *OK* i *Cancel* na desnoj.

![Dijaloški okvir čiji su gumbi razmaknuti: Help slijeva, OK i Cancel zdesna](../../en/widgets/shots/spacer.svg)

## U označavanju

Gumbi traže svoju širinu (`basis`) i nikakav udio u ostatku (`grow: 0`); razmaknica ne kaže ništa, pa raste.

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

## U Pythonu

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

## Svojstva

Nema vlastitih. Iscrtava se pozadinom svojeg razriješenog stila, pa ga pravilo stilske tablice ili `inline_style` može obojiti; u rasporedu prima naputke `basis` i `grow` kao i svako dijete (`grow` je 1 ako ne kaže drukčije).

`Spacer` je napisan samo u Pythonu: obična podklasa klase `Widget` s metodom `render`, bez polovice u označavanju. To je najmanji primjer komponente koja je samo Python.

## Vidi također

- [`Spacer` u referentnom priručniku knjižnice](../../../reference/navml/widgets/spacer/spacer.md#spacer)
- [HorizontalLayout](horizontal-layout.md), [VerticalLayout](vertical-layout.md), [ButtonRow](button-row.md)
- [Komponente](../08-components.md)
