<!-- source: 61af99a2ba22 -->
# VerticalLayout

Хүүхдүүд нэг нэгнийхээ доор, дээрээс доош, тус бүр байрлалын өргөнтэй адил. Байрлал хүүхэд бүрийн өндрийг өөрөө тооцдог тул хүүхдүүд нь `y`, `height` эсвэл `anchors` авахгүй: тус бүр `basis` ба `grow` гэсэн загварын заавраар (style hint) зай хүснэ. Байрлал өөрөө юу ч зурдаггүй.

![Шошготой оролтын мөрүүдийн багана, доод хэсэгтээ нэг эгнээ товчтой](../../en/widgets/shots/vertical-layout.svg)

## Тэмдэглэгээнд

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label
from navml.widgets.layout.horizontal_layout import HorizontalLayout
from navml.widgets.layout.vertical_layout import VerticalLayout

#: A column of captions and lines, then a row of buttons kept at the foot.
ConnectDialog(Dialog):
    modal_width: 40
    modal_height: 12
    title: "Connect"
    buttons: "none"

    VerticalLayout:
        x: 2
        y: 1
        anchors:
            right: 2
            bottom: 1

        Label:
            text: "~H~ost"
            link: host
            style:
                basis: 1
                grow: 0

        InputLine:
            id: host
            style:
                basis: 1
                grow: 0

        Label:
            text: "~U~ser"
            link: user
            style:
                basis: 1
                grow: 0

        InputLine:
            id: user
            style:
                basis: 1
                grow: 0

        #: Nothing in it: it takes the rows left over.
        Label:

        HorizontalLayout:
            spacing: 2
            justify: "center"
            style:
                basis: 2
                grow: 0

            Button:
                text: "~C~onnect"
                default: True
                style:
                    basis: 12
                    grow: 0

            Button:
                text: "Cancel"
                style:
                    basis: 10
                    grow: 0
```

Хоосон шошгоос бусад хүүхэд бүр тогтмол `basis` ба `grow: 0`-тэй, харин хоосон шошго үлдсэн зайг эзэлнэ: харилцах цонхыг өндөрсгөхөд товчнууд доод хэсэгтээ үлдэнэ. Байрлал доторх байрлал бол мөр, баганаас хайрцаг бүтээх арга юм.

## Python-д

<!-- shot: 46x14 -->
```python
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label
from navml.widgets.layout.horizontal_layout import HorizontalLayout
from navml.widgets.layout.vertical_layout import VerticalLayout

FIXED = {"basis": 1, "grow": 0}


def example() -> Dialog:
    dialog = Dialog(title="Connect", modal_width=40, modal_height=12, buttons="none")
    column = VerticalLayout(parent=dialog, x=2, y=1, width=36, height=9)
    for caption, value in (("~H~ost", "example.org"), ("~U~ser", "guest")):
        line = InputLine(value=value, inline_style=FIXED)
        Label(parent=column, text=caption, link=line, inline_style=FIXED)
        column.add(line)
    Label(parent=column)                                      # grows: the rest
    buttons = HorizontalLayout(parent=column, spacing=2, justify="center",
                               inline_style={"basis": 2, "grow": 0})
    Button("~C~onnect", parent=buttons, default=True, inline_style={"basis": 12, "grow": 0})
    Button("Cancel", parent=buttons, inline_style={"basis": 10, "grow": 0})
    return dialog
```

## Шинж чанарууд

| Шинж чанар | Анхдагч утга | Юу вэ |
|---|---|---|
| `spacing` | `0` | Харагдах хоёр хүүхдийн хоорондох хоосон мөрүүд. |
| `justify` | `"start"` | `start`, `center` эсвэл `end`: аль нь ч томрохгүй, баганыг дүүргэхгүй үед хүүхдүүд хаана байрлах. |

Хүүхэд бүр байрлалын уншдаг хоёр загварын зааврыг агуулна:

| Заавар (hint) | Анхдагч утга | Юу вэ |
|---|---|---|
| `basis` | `0` | Хүүхдийн хүсэх мөрүүд, эхэлж, дарааллаар олгогдоно. |
| `grow` | `1` | Бүх `basis` олгогдсоны дараа үлдсэн зай дахь жин; `0` нь түүнийг `basis` дээр нь барина. |

Нуугдсан хүүхэд зай ч, завсар ч авахгүй, тиймээс нэгийг нуухад зай хаагдана. Мөргүй үлдсэн хүүхэд өмнөх хүүхдүүдийг шахахын оронд тэг мөр хүртэл хасагдана.

## Мөн үзнэ үү

- [Сангийн лавлах дахь `VerticalLayout`](../../../reference/navml/widgets/layout/vertical_layout/vertical_layout.md#verticallayout)
- [HorizontalLayout](horizontal-layout.md), [GridLayout](grid-layout.md), [DockLayout](dock-layout.md), [StackLayout](stack-layout.md)
- [Харилцах цонх ба удирдлагын элементүүд](../09-dialogs-and-controls.md#байрлал)
