<!-- source: 61af99a2ba22 -->
# VerticalLayout

Uşaq elementlər bir-birinin altında, yuxarıdan aşağıya, hər biri yerləşmə enində. Yerləşmə hər uşaq elementin
hündürlüyünü özü hesablayır, buna görə də onun uşaq elementləri `y`, `height` və ya `anchors` almır: hər biri
`basis` və `grow` üslub ipucları ilə yer istəyir. Yerləşmə özü heç nə çəkmir.

![Yazıları olan daxiletmə sətirləri sütunu, aşağısında bir sıra düymə](../../en/widgets/shots/vertical-layout.svg)

## Nişanlamada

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

Boş yazıdan başqa hər uşaq elementin sabit basis-i və `grow: 0`-ı var, qalan yeri o boş yazı tutur: dialoqu
hündürləşdirin, düymələr aşağıda qalacaq. Qutu sətirlərdən və sütunlardan yerləşmə içində yerləşmə ilə qurulur.

## Python-da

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

## Xassələr

| Xassə | Standart | Nədir |
|---|---|---|
| `spacing` | `0` | İki görünən uşaq element arasındakı boş sətirlər. |
| `justify` | `"start"` | `start`, `center` və ya `end`: heç biri böyümədikdə və sütunu doldurmadıqda uşaq elementlərin harada durduğu. |

Hər uşaq element yerləşmənin oxuduğu iki üslub ipucu daşıyır:

| İpucu | Standart | Nədir |
|---|---|---|
| `basis` | `0` | Uşaq elementin istədiyi sətirlər, əvvəlcə, sıra ilə verilir. |
| `grow` | `1` | Hər basis verildikdən sonra qalan yerdəki çəkisi; `0` onu öz basis-ində saxlayır. |

Gizli uşaq elementə nə yer, nə də aralıq verilir, buna görə də birini gizlətmək boşluğu bağlayır. Heç sətri
qalmayan uşaq element özündən əvvəlkiləri sıxışdırmaq əvəzinə sıfır sətrə endirilir.

## Həmçinin baxın

- [`VerticalLayout` kitabxana arayışında](../../../reference/navml/widgets/layout/vertical_layout/vertical_layout.md#verticallayout)
- [HorizontalLayout](horizontal-layout.md), [GridLayout](grid-layout.md), [DockLayout](dock-layout.md), [StackLayout](stack-layout.md)
- [Dialoqlar və idarəetmə elementləri](../09-dialogs-and-controls.md#yerləşmələr)
