<!-- source: 150e2eb92d86 -->
# Spacer

Lege ruimte: een widget die zijn gebied vult met zijn achtergrond en verder niets. In een lay-out neemt hij de ruimte
in die overblijft en duwt zo zijn buren uit elkaar. Hier houdt hij *Help* links in een rij knoppen en *OK* en *Cancel*
rechts.

![Een dialoogvenster waarvan de knoppen uit elkaar staan: Help links, OK en Cancel rechts](../../en/widgets/shots/spacer.svg)

## In opmaak

De knoppen vragen om hun breedte (`basis`) en om geen deel van de rest (`grow: 0`); de spacer zegt niets, dus hij
groeit.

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

## Eigenschappen

Geen eigen eigenschappen. Hij wordt getekend in de achtergrond van zijn bepaalde stijl, dus een regel in een
stylesheet of een `inline_style` kan hem een kleur geven; in een lay-out neemt hij de hints `basis` en `grow` aan die
elk kind aanneemt (`grow` is 1, tenzij anders opgegeven).

`Spacer` is alleen in Python geschreven: een gewone subklasse van `Widget` met een `render`, zonder opmaakhelft. Het
is het kleinste voorbeeld van een component die alleen uit Python bestaat.

## Zie ook

- [`Spacer` in de bibliotheekreferentie](../../../reference/navml/widgets/spacer/spacer.md#spacer)
- [HorizontalLayout](horizontal-layout.md), [VerticalLayout](vertical-layout.md), [ButtonRow](button-row.md)
- [Componenten](../08-components.md)
