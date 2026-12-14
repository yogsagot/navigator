<!-- source: 579f523063ca -->
# GridLayout

Belirli sayıda sütun genişliğinde, satır satır doldurulan eşit hücrelerdeki alt öğeler. Kendisi hiçbir şey çizmez:
yalnızca alt öğelerini yerleştirir; bu yüzden burada bir iletişim kutusunda düğmelerden oluşan bir tuş takımını
tutarken gösterilir.

![Üçe üç bir ızgarada dokuz düğme bulunan bir iletişim kutusu](../../en/widgets/shots/grid-layout.svg)

## İşaretleme dilinde

Alt öğeler `x`, `y` ya da boyut almaz: yerleşim her birine bir hücre verir. Yerleşimin kendisi iletişim kutusunun
diğer her alt öğesi gibi yerleştirilir.

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.layout.grid_layout import GridLayout

#: A keypad.
KeypadDialog(Dialog):
    modal_width: 34
    modal_height: 14
    title: "Keypad"
    buttons: "ok"

    GridLayout:
        id: keys
        x: 2
        y: 2
        width: 30
        height: 8
        columns: 3
        spacing: 1

        Button:
            text: "~7~"
        Button:
            text: "~8~"
        Button:
            text: "~9~"
        Button:
            text: "~4~"
        Button:
            text: "~5~"
        Button:
            text: "~6~"
        Button:
            text: "~1~"
        Button:
            text: "~2~"
        Button:
            text: "~3~"
```

## Python'da

<!-- shot: 40x16 -->
```python
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.layout.grid_layout import GridLayout


def example() -> Dialog:
    dialog = Dialog(title="Keypad", buttons="ok", modal_width=34, modal_height=14)
    keys = GridLayout(parent=dialog, x=2, y=2, width=30, height=8, columns=3, spacing=1)
    for digit in "789456123":
        Button(f"~{digit}~", parent=keys)
    return dialog
```

Sonradan eklenen (`keys.add(...)`) ya da gizlenen (`button.visible = False`) bir alt öğe geri kalanları yeniden
düzenler: gizli bir alt öğe hücre almaz.

## Özellikler

| Özellik | Varsayılan | Nedir |
|---|---|---|
| `columns` | `1` | Bir satırdaki hücre sayısı. Görünür alt öğelerin gerektirdiği kadar satır vardır. |
| `spacing` | `0` | İki sütun arasındaki ve iki satır arasındaki boş hücreler. |

Her sütun diğerleri kadar geniş, her satır diğerleri kadar yüksektir; bölmeden artan hücreler son sütunlara ve
satırlara gider. Birleştirilmiş hücreler ve sütun başına boyutlar yoktur; alt öğelerin `basis` ve `grow` ipuçları yok
sayılır.

## Ayrıca bakınız

- [`GridLayout`, kütüphane başvurusunda](../../../reference/navml/widgets/layout/grid_layout/grid_layout.md#gridlayout)
- [HorizontalLayout](horizontal-layout.md), [VerticalLayout](vertical-layout.md), [DockLayout](dock-layout.md),
  [StackLayout](stack-layout.md)
- [İletişim kutuları ve denetim öğeleri](../09-dialogs-and-controls.md#yerleşimler)
