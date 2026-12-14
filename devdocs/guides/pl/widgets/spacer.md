<!-- source: 150e2eb92d86 -->
# Spacer

Puste miejsce: widżet, który wypełnia swój obszar tłem i niczym więcej. W układzie zajmuje pozostałą przestrzeń,
rozsuwając sąsiadów. Tutaj trzyma *Help* po lewej stronie rzędu przycisków, a *OK* i *Cancel* po prawej.

![Okno dialogowe z rozsuniętymi przyciskami: Help po lewej, OK i Cancel po prawej](../../en/widgets/shots/spacer.svg)

## W znacznikach

Przyciski proszą o swoją szerokość (`basis`) i o żaden udział w reszcie (`grow: 0`); odstęp nie mówi nic, więc
rośnie.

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

## W Pythonie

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

## Właściwości

Nie ma własnych. Jest rysowany w tle swojego wyliczonego stylu, więc reguła arkusza lub `inline_style` może go
pokolorować; w układzie przyjmuje wskazówki `basis` i `grow`, jak każde dziecko (`grow` wynosi 1, chyba że stanowi
inaczej).

`Spacer` jest napisany wyłącznie w Pythonie: zwykła podklasa `Widget` z `render`, bez połowy w znacznikach. To
najmniejszy przykład komponentu, który jest tylko Pythonem.

## Zobacz też

- [`Spacer` w dokumentacji biblioteki](../../../reference/navml/widgets/spacer/spacer.md#spacer)
- [HorizontalLayout](horizontal-layout.md), [VerticalLayout](vertical-layout.md), [ButtonRow](button-row.md)
- [Komponenty](../08-components.md)
