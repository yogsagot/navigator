<!-- source: 150e2eb92d86 -->
# Spacer

Üres hely: egy widget, amely a területét a hátterével tölti ki, és semmi mással. Egy elrendezésben elfoglalja a
megmaradt helyet, és szétnyomja a szomszédait. Itt a *Help* gombot egy gombsor bal oldalán tartja, az *OK* és a
*Cancel* gombot pedig a jobb oldalán.

![Párbeszédablak, amelynek a gombjai távol állnak egymástól: a Help bal oldalon, az OK és a Cancel jobb oldalon](../../en/widgets/shots/spacer.svg)

## A jelölőnyelvben

A gombok kérik a szélességüket (`basis`), és nem kérnek részt a maradékból (`grow: 0`); a távtartó nem mond
semmit, így ő nő.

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

## Pythonban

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

## Tulajdonságok

Sajátja nincs. Feloldott stílusának hátterével rajzolódik ki, így egy stíluslapszabály vagy egy `inline_style`
kiszínezheti; egy elrendezésben ugyanazokat a `basis` és `grow` tippeket fogadja, mint bármely gyermek (a `grow`
értéke 1, hacsak mást nem mond).

A `Spacer` kizárólag Pythonban íródott: egy közönséges `Widget`-alosztály egy `render` metódussal, jelölőnyelvi fél
nélkül. Ez a legkisebb példa egy csak Pythonból álló komponensre.

## Lásd még

- [`Spacer` a könyvtári referenciában](../../../reference/navml/widgets/spacer/spacer.md#spacer)
- [HorizontalLayout](horizontal-layout.md), [VerticalLayout](vertical-layout.md), [ButtonRow](button-row.md)
- [Komponensek](../08-components.md)
