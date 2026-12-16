<!-- source: 150e2eb92d86 -->
# Spacer

Boş ýer: öz meýdanyny diňe fony bilen dolduryp, başga hiç zat çyzmaýan widjet. Ýerleşişde ol galan ýeri eýeläp, goňşularyny biri-birinden daşlaşdyrýar. Bu ýerde ol düwmeler hatarynda *Help*-i çepde, *OK* we *Cancel*-y bolsa sagda saklaýar.

![Düwmeleri biri-birinden aýry duran dialog penjiresi: Help çepde, OK we Cancel sagda](../../en/widgets/shots/spacer.svg)

## Belgilemede

Düwmeler öz inini (`basis`) soraýar we galan ýerden paý soramaýar (`grow: 0`); spacer hiç zat aýtmaýar, şonuň üçin ol ulalýar.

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

## Python-da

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

## Häsiýetler

Özüniň häsiýetleri ýok. Ol özüniň kesgitlenen stiliniň fonunda çyzylýar, şonuň üçin stil tablisasynyň düzgüni ýa-da `inline_style` ony reňkläp biler; ýerleşişde ol islendik çaganyň alýan `basis` we `grow` maslahatlaryny alýar (başgaça aýdylmasa `grow` 1-dir).

`Spacer` diňe Python-da ýazylan: `render`-li, belgileme ýarymy bolmadyk adaty `Widget` kiçi klasy. Ol diňe Python-dan ybarat komponentiň iň kiçi mysalydyr.

## Şeýle hem serediň

- [`Spacer` kitaphana salgylanmasynda](../../../reference/navml/widgets/spacer/spacer.md#spacer)
- [HorizontalLayout](horizontal-layout.md), [VerticalLayout](vertical-layout.md), [ButtonRow](button-row.md)
- [Komponentler](../08-components.md)
