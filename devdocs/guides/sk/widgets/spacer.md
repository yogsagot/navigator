<!-- source: 150e2eb92d86 -->
# Spacer

Prázdne miesto: widget, ktorý vyplní svoju plochu pozadím a ničím iným. V rozložení zaberie zvyšné miesto a odtlačí
susedov od seba. Tu drží *Help* vľavo v rade tlačidiel a *OK* a *Cancel* vpravo.

![Dialógové okno, ktorého tlačidlá stoja oddelene: Help vľavo, OK a Cancel vpravo](../../en/widgets/shots/spacer.svg)

## V značkovaní

Tlačidlá žiadajú svoju šírku (`basis`) a žiadny podiel zo zvyšku (`grow: 0`); Spacer nepovie nič, takže rastie.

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

## V Pythone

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

## Vlastnosti

Žiadne vlastné. Vykresľuje sa pozadím svojho vyhodnoteného štýlu, takže ho môže zafarbiť pravidlo šablóny štýlov
alebo `inline_style`; v rozložení preberá pokyny `basis` a `grow` ako ktorýkoľvek potomok (`grow` je 1, ak neurčí
inak).

`Spacer` je napísaný len v Pythone: obyčajná podtrieda `Widget` s metódou `render`, bez polovice v značkovaní. Je to
najmenší príklad komponentu, ktorý je len v Pythone.

## Pozri tiež

- [`Spacer` v referenčnej príručke knižnice](../../../reference/navml/widgets/spacer/spacer.md#spacer)
- [HorizontalLayout](horizontal-layout.md), [VerticalLayout](vertical-layout.md), [ButtonRow](button-row.md)
- [Komponenty](../08-components.md)
