<!-- source: 150e2eb92d86 -->
# Spacer

Leerer Raum: ein Widget, das seine Fläche mit seinem Hintergrund füllt und mit nichts sonst. In einem Layout nimmt es
den übrigen Platz ein und schiebt seine Nachbarn auseinander. Hier hält es *Help* links in einer Reihe von
Schaltflächen und *OK* und *Cancel* rechts.

![Ein Dialog, dessen Schaltflächen auseinanderstehen: Help links, OK und Cancel rechts](../../en/widgets/shots/spacer.svg)

## In Markup

Die Schaltflächen verlangen ihre Breite (`basis`) und keinen Anteil am Rest (`grow: 0`); der Spacer sagt nichts,
also wächst er.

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

## In Python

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

## Eigenschaften

Keine eigenen. Er wird im Hintergrund seines aufgelösten Stils gezeichnet, sodass eine Stylesheet-Regel oder ein
`inline_style` ihn färben kann; in einem Layout nimmt er die Hinweise `basis` und `grow` an wie jedes Kind (`grow` ist
1, sofern er nichts anderes angibt).

`Spacer` ist allein in Python geschrieben: eine gewöhnliche `Widget`-Unterklasse mit einem `render`, ohne
Markup-Hälfte. Er ist das kleinste Beispiel einer Komponente, die nur aus Python besteht.

## Siehe auch

- [`Spacer` in der Bibliotheksreferenz](../../../reference/navml/widgets/spacer/spacer.md#spacer)
- [HorizontalLayout](horizontal-layout.md), [VerticalLayout](vertical-layout.md), [ButtonRow](button-row.md)
- [Komponenten](../08-components.md)
