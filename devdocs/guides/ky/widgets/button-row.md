<!-- source: ae6b7e0dd26f -->
# ButtonRow

Диалогдун өз баскычтар катары: ар бир баскыч бирдей кеңдикте, ортосунда эки уячадан, борбордо. Диалог болбосо кол менен жайгаштыра турган баскычтарды жайгаштырган [HorizontalLayout](horizontal-layout.md).

![Өз баскычтар катары бар диалог: Replace, Skip жана Cancel деген үч баскыч](../../en/widgets/shots/button-row.svg)

## Белгилөөдө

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

`buttons: "none"` диалогдун өз OK жана Cancel баскычтарын алып салат; `buttons_row` алардын ордуна ушуларды тизмелейт, ошондуктан алар диалогдун өз баскычтары сыяктуу Tab тартибинде акыркы болуп келет.

## Python'до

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

## Касиеттер

| Касиет | Демейки | Эмне |
|---|---|---|
| `button_width` | `11` | Ар бир баскычка тийген уячалар (тогузу бет жана белгилер үчүн, бирөө көлөкө үчүн, бирөө аралык үчүн); `0` ар бирин аталышына жараша өлчөйт. |
| `spacing` | `2` | Эки баскычтын ортосундагы уячалар. |
| `justify` | `"center"` | Катар кайда турат; эч нерсе чоңойбойт, ошондуктан баскычтар борбордо калат. |

Башкача айтылбаса, катар эки сап бийиктикте болот. Баланын `style:` блогундагы өз `basis` (жана `grow`) мааниси `button_width` маанисинен үстөм болот, ал эми жашырылган баскыч өз ордун бошотот, ошондуктан калгандары борбордо калат.

## Ошондой эле караңыз

- [`ButtonRow` китепкананын маалымдамасында](../../../reference/navml/widgets/dialog/button_row/button_row.md#buttonrow)
- [Button](button.md), [Dialog](dialog.md), [HorizontalLayout](horizontal-layout.md)
- [Диалогдор жана башкаруу элементтери](../09-dialogs-and-controls.md)
