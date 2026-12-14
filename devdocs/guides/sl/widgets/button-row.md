<!-- source: ae6b7e0dd26f -->
# ButtonRow

Lastna vrsta gumbov pogovornega okna: vsi gumbi enako široki, dve celici narazen, na sredini. To je
[HorizontalLayout](horizontal-layout.md), ki postavi gumbe, ki bi jih pogovorno okno sicer postavilo ročno.

![Pogovorno okno z lastno vrsto treh gumbov: Replace, Skip in Cancel](../../en/widgets/shots/button-row.svg)

## V oznakah

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.button_row import ButtonRow
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText

#: Ask what to do with a file that is already there.
OverwriteDialog(Dialog):
    modal_width: 50
    modal_height: 8
    title: "Copy"
    buttons: "none"
    buttons_row: (replace, skip, abandon)

    StaticText:
        x: 2
        y: 2
        anchors:
            right: 2
        text: "readme.txt is already there."

    ButtonRow:
        anchors:
            left: 0
            right: 0
            bottom: 2
        Button:
            id: replace
            text: "~R~eplace"
            default: True
            on_click: root.close("replace")
        Button:
            id: skip
            text: "~S~kip"
            on_click: root.close("skip")
        Button:
            id: abandon
            text: "Cancel"
            on_click: root.close(None)
```

`buttons: "none"` opusti lastna gumba pogovornega okna OK in Cancel; `buttons_row` namesto njiju navede te, zato so v
zaporedju tipke Tab zadnji, kot bi bili lastni gumbi pogovornega okna.

## V Pythonu

<!-- shot: 56x10 -->
```python
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.button_row import ButtonRow
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText


def example() -> Dialog:
    dialog = Dialog(title="Copy", buttons="none", modal_width=50, modal_height=8)
    StaticText(parent=dialog, x=2, y=2, width=46, text="readme.txt is already there.")
    row = ButtonRow(parent=dialog, x=0, y=4, width=50)
    Button("~R~eplace", parent=row, default=True)
    Button("~S~kip", parent=row)
    Button("Cancel", parent=row)
    return dialog
```

## Lastnosti

| Lastnost | Privzeto | Kaj je |
|---|---|---|
| `button_width` | `11` | Celice, ki jih dobi vsak gumb (devet za lice in oznake, ena za senco, ena za zrak); `0` vsakemu določi širino po napisu. |
| `spacing` | `2` | Celice med dvema gumboma. |
| `justify` | `"center"` | Kje stoji vrsta; nič se ne raztegne, zato gumbi ostanejo na sredini. |

Vrsta je visoka dve vrstici, razen če pove drugače. Otrokova lastna `basis` (in `grow`) v njegovem bloku `style:`
ima prednost pred `button_width`, skrit gumb pa odstopi svoje mesto, da ostali ostanejo na sredini.

## Glejte tudi

- [`ButtonRow` v referenčnem priročniku knjižnice](../../../reference/navml/widgets/dialog/button_row/button_row.md#buttonrow)
- [Button](button.md), [Dialog](dialog.md), [HorizontalLayout](horizontal-layout.md)
- [Pogovorna okna in kontrolniki](../09-dialogs-and-controls.md)
