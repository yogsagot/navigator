<!-- source: 61af99a2ba22 -->
# VerticalLayout

Yukarıdan aşağıya, biri ötekinin altında dizilmiş alt öğeler; her biri yerleşim kadar geniş. Her alt öğenin yüksekliğini yerleşim hesaplar; bu yüzden alt öğeleri `y`, `height` ya da `anchors` almaz: her biri yer isteğini `basis` ve `grow` stil ipuçlarıyla bildirir. Bir yerleşim kendisi hiçbir şey çizmez.

![Etiketli giriş satırlarından oluşan bir sütun, dibinde bir sıra düğme](../../en/widgets/shots/vertical-layout.svg)

## İşaretleme dilinde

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

Kalan yeri alan boş etiket dışında her alt öğenin sabit bir temel payı ve `grow: 0`'ı vardır: iletişim kutusunu uzatın, düğmeler dipte kalır. Bir kutu satırlardan ve sütunlardan, bir yerleşimin içine yerleşim koyarak kurulur.

## Python'da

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

## Özellikler

| Özellik | Varsayılan | Nedir |
|---|---|---|
| `spacing` | `0` | Görünür iki alt öğe arasındaki boş satırlar. |
| `justify` | `"start"` | `start`, `center` ya da `end`: hiçbiri büyümediğinde ve sütunu doldurmadıklarında alt öğelerin nerede durduğu. |

Her alt öğe, yerleşimin okuduğu iki stil ipucu taşır:

| İpucu | Varsayılan | Nedir |
|---|---|---|
| `basis` | `0` | Alt öğenin istediği satırlar; önce ve sırayla verilir. |
| `grow` | `1` | Her temel pay verildikten sonra kalandaki ağırlığı; `0` onu temel payında tutar. |

Gizli bir alt öğe ne yer ne de aralık alır; bu yüzden birini gizlemek boşluğu kapatır. Hiç satırı kalmayan bir alt öğe, kendinden öncekileri sıkıştırmak yerine sıfıra kırpılır.

## Ayrıca bakınız

- [`VerticalLayout`, kütüphane başvurusunda](../../../reference/navml/widgets/layout/vertical_layout/vertical_layout.md#verticallayout)
- [HorizontalLayout](horizontal-layout.md), [GridLayout](grid-layout.md), [DockLayout](dock-layout.md), [StackLayout](stack-layout.md)
- [İletişim kutuları ve denetim öğeleri](../09-dialogs-and-controls.md#yerleşimler)
