<!-- source: 150e2eb92d86 -->
# Spacer

Cihê vala: widgetek ku qada xwe bi paşxaneya xwe tije dike û tiştekî din na. Di rêzkirinekê de cihê ku dimîne digire, cîranên xwe ji hev dûr dixe. Li vir ew *Help* li çepê rêzeke bişkojkan û *OK* û *Cancel* li rastê dihêle.

![Diyalogek ku bişkojkên wê ji hev dûr in: Help li çepê, OK û Cancel li rastê](../../en/widgets/shots/spacer.svg)

## Di nîşankirinê de

Bişkojk firehiya xwe (`basis`) dixwazin û ti para ji yê mayî naxwazin (`grow: 0`); spacer tiştekî nabêje, ji ber vê yekê mezin dibe.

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

## Di Python-ê de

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

## Taybetmendî

Taybetmendiyên wê yên xwe tune. Ew bi paşxaneya şêwaza xwe ya çareserkirî tê xêz kirin, ji ber vê yekê qaîdeyeke pelê şêwazan an `inline_style`-ek dikare wê reng bike; di rêzkirinekê de ew şîretên `basis` û `grow` digire ku her zarok digire (`grow` 1 e heke tiştekî din nebêje).

`Spacer` tenê bi Python hatiye nivîsandin: subclass-eke asayî ya `Widget` bi `render`-ekê, bê nîvê nîşankirinê. Ew mînaka herî biçûk a pêkhateyeke ku tenê Python e.

## Binêre jî

- [`Spacer` di referansa pirtûkxaneyê de](../../../reference/navml/widgets/spacer/spacer.md#spacer)
- [HorizontalLayout](horizontal-layout.md), [VerticalLayout](vertical-layout.md), [ButtonRow](button-row.md)
- [Pêkhate](../08-components.md)
