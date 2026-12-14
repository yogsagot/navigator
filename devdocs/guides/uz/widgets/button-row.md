<!-- source: ae6b7e0dd26f -->
# ButtonRow

Muloqot oynasining oʻz tugmalar qatori: har bir tugma bir xil kenglikda, oraligʻi ikki katak, markazda. Muloqot oynasi
aks holda qoʻlda joylashtiradigan tugmalarni joylashtiradigan [HorizontalLayout](horizontal-layout.md).

![Oʻz tugmalar qatori bor muloqot oynasi, uchta tugma: Replace, Skip va Cancel](../../en/widgets/shots/button-row.svg)

## Belgilashda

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

`buttons: "none"` muloqot oynasining oʻz OK va Cancel tugmalarini olib tashlaydi; ularning oʻrniga `buttons_row`
ushbularni sanab oʻtadi, shunda ular xuddi muloqot oynasining oʻz tugmalari kabi Tab tartibida oxirida keladi.

## Python da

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

## Xususiyatlar

| Xususiyat | Standart | Nima u |
|---|---|---|
| `button_width` | `11` | Har bir tugmaga beriladigan kataklar (toʻqqiztasi yuzasi va belgilari uchun, bittasi soya, bittasi boʻsh joy); `0` har birini oʻz sarlavhasiga qarab oʻlchaydi. |
| `spacing` | `2` | Ikki tugma orasidagi kataklar. |
| `justify` | `"center"` | Qator qayerda turishi; hech narsa choʻzilmaydi, shuning uchun tugmalar markazda qoladi. |

Boshqacha aytilmagan boʻlsa, qator ikki qator balandlikda boʻladi. Bola vidjetning `style:` idagi oʻz `basis` i (va
`grow` i) `button_width` dan ustun keladi, yashirin tugma esa oʻz oʻrnini boʻshatadi, shunda qolganlari markazda
qoladi.

## Shuningdek qarang

- [`ButtonRow` kutubxona maʼlumotnomasida](../../../reference/navml/widgets/dialog/button_row/button_row.md#buttonrow)
- [Button](button.md), [Dialog](dialog.md), [HorizontalLayout](horizontal-layout.md)
- [Muloqot oynalari va boshqaruv elementlari](../09-dialogs-and-controls.md)
