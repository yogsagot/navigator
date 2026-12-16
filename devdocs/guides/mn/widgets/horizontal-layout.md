<!-- source: c5561b764015 -->
# HorizontalLayout

Хүүхдүүд зэрэгцэн, зүүнээс баруун тийш, тус бүр байрлалын өндөртэй адил. Байрлал хүүхэд бүрийн өргөнийг өөрөө тооцдог тул хүүхдүүд нь `x`, `width` эсвэл `anchors` авахгүй: тус бүр `basis` ба `grow` гэсэн загварын заавраар (style hint) зай хүснэ. Байрлал өөрөө юу ч зурдаггүй.

![Хайлтын мөр: шошго, үлдсэн зайг эзлэх оролтын мөр ба товч](../../en/widgets/shots/horizontal-layout.svg)

## Тэмдэглэгээнд

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label
from navml.widgets.layout.horizontal_layout import HorizontalLayout

#: A search row: the label and the button keep their size, the input line takes the rest.
SearchDialog(Dialog):
    modal_width: 50
    modal_height: 9
    title: "Search"
    buttons: "ok-cancel"

    HorizontalLayout:
        x: 2
        y: 2
        height: 1
        spacing: 1
        anchors:
            right: 2

        Label:
            text: "~F~ind"
            link: pattern
            style:
                basis: 5
                grow: 0

        InputLine:
            id: pattern

        Button:
            text: "~N~ext"
            flat: True
            style:
                basis: 10
                grow: 0
```

Харилцах цонхыг сунгахад зөвхөн оролтын мөр томорно. Юу ч заагаагүй хүүхэд `grow: 1` байх бөгөөд үлдсэн зайг ах дүүстэйгээ тэнцүү хуваана. Загварын хүснэгтийн дүрэм үүнийг бүхэл классад нэг дор хэлж болно: `Dialog Button { basis: 10; grow: 0 }`.

Хүүхэд бүр байрлалын өндөртэй адил. Мөр нэг өндөртэй тул товч `flat` байна, учир нь товчны сүүдэрт хоёр дахь мөр хэрэгтэй.

## Python-д

<!-- shot: 56x11 -->
```python
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label
from navml.widgets.layout.horizontal_layout import HorizontalLayout


def example() -> Dialog:
    dialog = Dialog(title="Search", modal_width=50, modal_height=9)
    row = HorizontalLayout(parent=dialog, x=2, y=2, width=46, height=1, spacing=1)
    pattern = InputLine(value="*.py")
    Label(parent=row, text="~F~ind", link=pattern, inline_style={"basis": 5, "grow": 0})
    row.add(pattern)
    Button("~N~ext", parent=row, flat=True, inline_style={"basis": 10, "grow": 0})
    return dialog
```

Аль хэдийн бүтээгдсэн виджет дээр `merge_style({"basis": 10, "grow": 0})` зааврыг түүнд байгаа дээр нэмнэ.

## Шинж чанарууд

| Шинж чанар | Анхдагч утга | Юу вэ |
|---|---|---|
| `spacing` | `0` | Харагдах хоёр хүүхдийн хоорондох хоосон нүднүүд. |
| `justify` | `"start"` | `start`, `center` эсвэл `end`: аль нь ч томрохгүй, мөрийг дүүргэхгүй үед хүүхдүүд хаана байрлах. |

Хүүхэд бүр байрлалын уншдаг хоёр загварын зааврыг агуулна:

| Заавар (hint) | Анхдагч утга | Юу вэ |
|---|---|---|
| `basis` | `0` | Хүүхдийн хүсэх нүднүүд, эхэлж, дарааллаар олгогдоно. |
| `grow` | `1` | Бүх `basis` олгогдсоны дараа үлдсэн зай дахь жин; `0` нь түүнийг `basis` дээр нь барина. |

Нуугдсан хүүхэд зай ч, завсар ч авахгүй. Хүүхдийн загварыг өөрчлөх эсвэл нуухад бусдыг дахин байрлуулна.

## Мөн үзнэ үү

- [Сангийн лавлах дахь `HorizontalLayout`](../../../reference/navml/widgets/layout/horizontal_layout/horizontal_layout.md#horizontallayout)
- [VerticalLayout](vertical-layout.md), [GridLayout](grid-layout.md), [DockLayout](dock-layout.md), [Field](field.md)
- [Харилцах цонх ба удирдлагын элементүүд](../09-dialogs-and-controls.md#байрлал)
