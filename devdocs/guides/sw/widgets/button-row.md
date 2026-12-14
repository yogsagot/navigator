<!-- source: ae6b7e0dd26f -->
# ButtonRow

Safu ya vitufe vya kisanduku cha mazungumzo chenyewe: kila kitufe upana mmoja, seli mbili kati yao, katikati. Ni [HorizontalLayout](horizontal-layout.md) inayoweka vitufe ambavyo kisanduku cha mazungumzo kingeviweka vinginevyo kwa mkono.

![Kisanduku cha mazungumzo chenye safu yake ya vitufe vitatu: Replace, Skip na Cancel](../../en/widgets/shots/button-row.svg)

## Katika markup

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

`buttons: "none"` huondoa *Sawa* na *Ghairi* za kisanduku chenyewe; `buttons_row` huorodhesha hivi badala yake, ili vije mwisho katika mpangilio wa Tab kama vile vya kisanduku chenyewe vingekuja.

## Katika Python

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

## Sifa

| Sifa | Chaguomsingi | Ni nini |
|---|---|---|
| `button_width` | `11` | Seli ambazo kila kitufe hupata (tisa za uso na alama, moja ya kivuli, moja ya nafasi); `0` hupima kila kimoja kwa maelezo yake. |
| `spacing` | `2` | Seli kati ya vitufe viwili. |
| `justify` | `"center"` | Mahali safu inaposimama; hakuna kinachokua, kwa hiyo vitufe hubaki katikati. |

Safu ina urefu wa safu mbili isipokuwa ikisema vinginevyo. `basis` (na `grow`) ya mtoto mwenyewe katika `style:` yake hushinda `button_width`, na kitufe kilichofichwa huachia nafasi yake ili vilivyobaki vibaki katikati.

## Tazama pia

- [`ButtonRow` katika marejeo ya maktaba](../../../reference/navml/widgets/dialog/button_row/button_row.md#buttonrow)
- [Button](button.md), [Dialog](dialog.md), [HorizontalLayout](horizontal-layout.md)
- [Visanduku vya mazungumzo na vidhibiti](../09-dialogs-and-controls.md)
