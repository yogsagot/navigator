<!-- source: 150e2eb92d86 -->
# Spacer

Prazen prostor: gradnik, ki svoje območje zapolni z ozadjem in ničesar drugega. V postavitvi zavzame prostor, ki
ostane, in razmakne svoje sosede. Tukaj drži *Help* na levi strani vrste gumbov, *OK* in *Cancel* pa na desni.

![Pogovorno okno z razmaknjenimi gumbi: Help na levi, OK in Cancel na desni](../../en/widgets/shots/spacer.svg)

## V oznakah

Gumbi zahtevajo svojo širino (`basis`) in nobenega deleža preostanka (`grow: 0`); razmik ne pove ničesar, zato se
raztegne.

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

## V Pythonu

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

## Lastnosti

Lastnih nima. Izrisan je v ozadju svojega razrešenega sloga, zato ga lahko obarva pravilo slogovne datoteke ali
`inline_style`; v postavitvi sprejme namiga za postavitev `basis` in `grow`, ki ju sprejme vsak otrok (`grow` je 1,
razen če pove drugače).

`Spacer` je napisan samo v Pythonu: navaden podrazred razreda `Widget` z metodo `render`, brez polovice v oznakah. Je
najmanjši primer komponente, ki je samo v Pythonu.

## Glejte tudi

- [`Spacer` v referenčnem priročniku knjižnice](../../../reference/navml/widgets/spacer/spacer.md#spacer)
- [HorizontalLayout](horizontal-layout.md), [VerticalLayout](vertical-layout.md), [ButtonRow](button-row.md)
- [Komponente](../08-components.md)
