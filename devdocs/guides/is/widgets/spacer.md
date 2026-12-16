<!-- source: 150e2eb92d86 -->
# Spacer

Autt rými: viðmótshluti sem fyllir svæði sitt með bakgrunni sínum og engu öðru. Í uppröðun tekur hann plássið sem eftir er og ýtir nágrönnum sínum í sundur. Hér heldur hann *Help* vinstra megin í hnapparöð og *OK* og *Cancel* hægra megin.

![Svargluggi þar sem hnapparnir standa hver frá öðrum: Help til vinstri, OK og Cancel til hægri](../../en/widgets/shots/spacer.svg)

## Í ívafi

Hnapparnir biðja um breidd sína (`basis`) og engan hlut af afganginum (`grow: 0`); bilið segir ekkert, svo að það vex.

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

## Í Python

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

## Eiginleikar

Engir eigin. Hann er teiknaður í bakgrunnslit þess stíls sem gildir um hann, svo að regla í stílblaði eða `inline_style` getur litað hann; í uppröðun tekur hann við vísbendingunum `basis` og `grow` sem hvaða barn sem er tekur við (`grow` er 1 nema hann segi annað).

`Spacer` er skrifaður í Python einu saman: venjulegur undirklasi af `Widget` með `render`, enginn ívafshelmingur. Hann er minnsta dæmið um íhlut sem er aðeins Python.

## Sjá einnig

- [`Spacer` í uppflettiriti forritasafns](../../../reference/navml/widgets/spacer/spacer.md#spacer)
- [HorizontalLayout](horizontal-layout.md), [VerticalLayout](vertical-layout.md), [ButtonRow](button-row.md)
- [Íhlutir](../08-components.md)
