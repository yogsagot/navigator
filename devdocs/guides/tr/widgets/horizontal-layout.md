<!-- source: c5561b764015 -->
# HorizontalLayout

Yan yana, soldan sağa dizilmiş alt öğeler; her biri yerleşim kadar yüksek. Her alt öğenin genişliğini yerleşim hesaplar; bu yüzden alt öğeleri `x`, `width` ya da `anchors` almaz: her biri yer isteğini `basis` ve `grow` stil ipuçlarıyla bildirir. Bir yerleşim kendisi hiçbir şey çizmez.

![Bir arama satırı: bir etiket, kalan yeri alan bir giriş satırı ve bir düğme](../../en/widgets/shots/horizontal-layout.svg)

## İşaretleme dilinde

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

İletişim kutusunu genişletin; yalnızca giriş satırı büyür. Hiçbir şey belirtmeyen bir alt öğe `grow: 1` alır ve kalan yeri kardeşleriyle eşit paylaşır. Bir stil sayfası kuralı bunu bütün bir sınıf için birden söyler: `Dialog Button { basis: 10; grow: 0 }`.

Her alt öğe yerleşim kadar yüksektir. Satır bir hücre yüksekliğindedir, bu yüzden düğme `flat`'tir; çünkü bir düğmenin gölgesi ikinci bir satır ister.

## Python'da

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

Önceden kurulmuş bir widget'ta `merge_style({"basis": 10, "grow": 0})` ipuçlarını onun sahip olduklarına ekler.

## Özellikler

| Özellik | Varsayılan | Nedir |
|---|---|---|
| `spacing` | `0` | Görünür iki alt öğe arasındaki boş hücreler. |
| `justify` | `"start"` | `start`, `center` ya da `end`: hiçbiri büyümediğinde ve satırı doldurmadıklarında alt öğelerin nerede durduğu. |

Her alt öğe, yerleşimin okuduğu iki stil ipucu taşır:

| İpucu | Varsayılan | Nedir |
|---|---|---|
| `basis` | `0` | Alt öğenin istediği hücreler; önce ve sırayla verilir. |
| `grow` | `1` | Her temel pay verildikten sonra kalandaki ağırlığı; `0` onu temel payında tutar. |

Gizli bir alt öğe ne yer ne de aralık alır. Bir alt öğenin stilini değiştirmek ya da onu gizlemek kalanları yeniden düzenler.

## Ayrıca bakınız

- [`HorizontalLayout`, kütüphane başvurusunda](../../../reference/navml/widgets/layout/horizontal_layout/horizontal_layout.md#horizontallayout)
- [VerticalLayout](vertical-layout.md), [GridLayout](grid-layout.md), [DockLayout](dock-layout.md), [Field](field.md)
- [İletişim kutuları ve denetim öğeleri](../09-dialogs-and-controls.md#yerleşimler)
