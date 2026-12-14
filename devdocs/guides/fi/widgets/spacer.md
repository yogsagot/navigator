<!-- source: 150e2eb92d86 -->
# Spacer

Tyhjää tilaa: widget, joka täyttää alueensa taustallaan eikä millään muulla. Asettelussa se ottaa jäljelle jäävän
tilan ja työntää naapurinsa erilleen. Tässä se pitää *Help*-painikkeen painikerivin vasemmalla ja *OK*- ja
*Cancel*-painikkeet oikealla.

![Valintaikkuna, jonka painikkeet ovat erillään: Help vasemmalla, OK ja Cancel oikealla](../../en/widgets/shots/spacer.svg)

## Merkintäkielellä

Painikkeet pyytävät leveytensä (`basis`) eivätkä osuutta lopusta (`grow: 0`); välike ei sano mitään, joten se
kasvaa.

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

## Pythonilla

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

## Ominaisuudet

Ei omia. Se piirretään ratkaistun tyylinsä taustavärillä, joten tyylitiedoston sääntö tai `inline_style` voi värittää
sen; asettelussa se ottaa `basis`- ja `grow`-vihjeet, kuten mikä tahansa lapsi (`grow` on 1, ellei toisin sanota).

`Spacer` on kirjoitettu pelkällä Pythonilla: tavallinen `Widget`-aliluokka, jolla on `render`, ilman merkintäpuolta.
Se on pienin esimerkki komponentista, joka on pelkkää Pythonia.

## Katso myös

- [`Spacer` kirjastoviitteessä](../../../reference/navml/widgets/spacer/spacer.md#spacer)
- [HorizontalLayout](horizontal-layout.md), [VerticalLayout](vertical-layout.md), [ButtonRow](button-row.md)
- [Komponentit](../08-components.md)
