<!-- source: 150e2eb92d86 -->
# Spacer

Хоосон зай: талбайгаа зөвхөн арын өнгөөрөө дүүргэдэг виджет. Байрлал дотор үлдсэн зайг эзэлж, хөршүүдээ түлхэн холдуулна. Энд нэг эгнээ товчны зүүн талд *Help*-ийг, баруун талд *OK* ба *Cancel*-ийг байлгаж байна.

![Товчнууд нь тусдаа байрласан харилцах цонх: зүүн талд Help, баруун талд OK ба Cancel](../../en/widgets/shots/spacer.svg)

## Тэмдэглэгээнд

Товчнууд өөрсдийн өргөнийг (`basis`) хүсч, үлдсэнээс хувь хүсэхгүй (`grow: 0`); Spacer юу ч заахгүй тул сунана.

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

## Python-д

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

## Шинж чанарууд

Өөрийн шинж чанаргүй. Тодорхойлогдсон загварынхаа арын өнгөөр зурагддаг тул загварын хүснэгтийн дүрэм эсвэл `inline_style` түүнийг будаж чадна; байрлал дотор ямар ч хүүхдийн авдаг `basis` ба `grow` зааврыг авна (өөрөөр заагаагүй бол `grow` нь 1).

`Spacer` зөвхөн Python-оор бичигдсэн: `render`-тэй энгийн `Widget` дэд класс, тэмдэглэгээний хагасгүй. Энэ бол зөвхөн Python-оос бүрдэх компонентын хамгийн жижиг жишээ.

## Мөн үзнэ үү

- [Сангийн лавлах дахь `Spacer`](../../../reference/navml/widgets/spacer/spacer.md#spacer)
- [HorizontalLayout](horizontal-layout.md), [VerticalLayout](vertical-layout.md), [ButtonRow](button-row.md)
- [Компонентууд](../08-components.md)
