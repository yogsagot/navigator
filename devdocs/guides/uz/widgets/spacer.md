<!-- source: 150e2eb92d86 -->
# Spacer

Boʻsh joy: oʻz maydonini faqat fon bilan toʻldiradigan vidjet. Joylashuvda u qolgan joyni egallab, qoʻshnilarini bir-biridan
uzoqlashtiradi. Bu yerda u tugmalar qatorida *Help* ni chapda, *OK* va *Cancel* ni esa oʻngda ushlab turadi.

![Tugmalari bir-biridan ajralib turgan muloqot oynasi: Help chapda, OK va Cancel oʻngda](../../en/widgets/shots/spacer.svg)

## Belgilashda

Tugmalar oʻz kengligini (`basis`) soʻraydi va qolgan joydan ulush soʻramaydi (`grow: 0`); spacer hech narsa
demaydi, shuning uchun u choʻziladi.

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

## Python da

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

## Xususiyatlar

Oʻziniki yoʻq. U aniqlangan uslubining fon rangida chiziladi, shuning uchun uni uslublar jadvali qoidasi yoki
`inline_style` boʻyashi mumkin; joylashuvda u istalgan bola vidjet oladigan `basis` va `grow` maslahatlarini oladi
(boshqacha aytilmagan boʻlsa, `grow` 1 ga teng).

`Spacer` faqat Python da yozilgan: `render` i bor oddiy `Widget` quyi sinfi, belgilash yarmi yoʻq. Bu faqat Python
dan iborat komponentning eng kichik misoli.

## Shuningdek qarang

- [`Spacer` kutubxona maʼlumotnomasida](../../../reference/navml/widgets/spacer/spacer.md#spacer)
- [HorizontalLayout](horizontal-layout.md), [VerticalLayout](vertical-layout.md), [ButtonRow](button-row.md)
- [Komponentlar](../08-components.md)
