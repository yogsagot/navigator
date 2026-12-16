<!-- source: ae6b7e0dd26f -->
# ButtonRow

Харилцах цонхны өөрийн нэг эгнээ товч: товч бүр ижил өргөнтэй, хооронд нь хоёр нүдний зайтай, төвд байрлана. Харилцах цонхны өөрөө гараар байрлуулах байсан товчнуудыг байрлуулдаг [HorizontalLayout](horizontal-layout.md) юм.

![Өөрийн гурван товчтой харилцах цонх: Replace, Skip ба Cancel](../../en/widgets/shots/button-row.svg)

## Тэмдэглэгээнд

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

`buttons: "none"` нь харилцах цонхны өөрийн OK ба Cancel товчийг хасна; `buttons_row` оронд нь эдгээрийг жагсаадаг тул харилцах цонхны өөрийн товчнуудын адил Tab-ын дараалалд хамгийн сүүлд орно.

## Python-д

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

## Шинж чанарууд

| Шинж чанар | Анхдагч утга | Юу вэ |
|---|---|---|
| `button_width` | `11` | Товч бүрийн авах нүд (есөн нь нүүр ба тэмдэгт, нэг нь сүүдэр, нэг нь зай); `0` бол товч бүрийг бичвэрээр нь хэмжинэ. |
| `spacing` | `2` | Хоёр товчны хоорондох нүд. |
| `justify` | `"center"` | Эгнээ хаана байрлах; юу ч сунадаггүй тул товчнууд төвдөө үлдэнэ. |

Өөрөөр заагаагүй бол эгнээ хоёр мөр өндөртэй. Хүүхдийн `style:` доторх өөрийн `basis` (ба `grow`) нь `button_width`-ээс давуу эрхтэй, нуугдсан товч өөрийн байраа чөлөөлдөг тул бусад нь төвдөө үлдэнэ.

## Мөн үзнэ үү

- [Сангийн лавлах дахь `ButtonRow`](../../../reference/navml/widgets/dialog/button_row/button_row.md#buttonrow)
- [Button](button.md), [Dialog](dialog.md), [HorizontalLayout](horizontal-layout.md)
- [Харилцах цонх ба удирдлагын элементүүд](../09-dialogs-and-controls.md)
