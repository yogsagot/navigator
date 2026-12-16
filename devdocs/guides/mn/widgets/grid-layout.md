<!-- source: 579f523063ca -->
# GridLayout

Хүүхдүүдийг тогтмол тооны баганатай тэнцүү нүднүүдэд мөр мөрөөр нь дүүргэж байрлуулна. Өөрөө юу ч зурдаггүй: зөвхөн
хүүхдүүдээ байрлуулдаг тул энд харилцах цонхон дахь товчнуудын тоон товчлуурыг агуулсан байдлаар харуулав.

![Гурав гурваар торонд байрласан есөн товчтой харилцах цонх](../../en/widgets/shots/grid-layout.svg)

## Тэмдэглэгээнд

Хүүхдүүд `x`, `y` эсвэл хэмжээ авахгүй: байрлал тус бүрд нь нүд өгнө. Байрлал өөрөө харилцах цонхны бусад
хүүхэдтэй адил байрлана.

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

## Python-д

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

Дараа нэмсэн хүүхэд (`keys.add(...)`) эсвэл нуусан хүүхэд (`button.visible = False`) бусдыг дахин байрлуулна: нуусан
хүүхэд нүд авахгүй.

## Шинж чанарууд

| Шинж чанар | Анхдагч утга | Юу вэ |
|---|---|---|
| `columns` | `1` | Нэг мөрөнд хэдэн нүд. Мөрийн тоо харагдах хүүхдүүдэд хэрэгтэй хэмжээгээр байна. |
| `spacing` | `0` | Хоёр баганын хооронд, мөн хоёр мөрийн хоорондох хоосон нүднүүд. |

Багана бүр бусадтайгаа ижил өргөн, мөр бүр ижил өндөр; хуваахад үлдсэн нүднүүд сүүлийн багана ба мөрүүдэд очно. Нэгтгэсэн
нүд (span) ба баганын тусдаа хэмжээ байхгүй бөгөөд хүүхдүүдийн `basis` ба `grow` заавар үл тоогдоно.

## Мөн үзнэ үү

- [Сангийн лавлах дахь `GridLayout`](../../../reference/navml/widgets/layout/grid_layout/grid_layout.md#gridlayout)
- [HorizontalLayout](horizontal-layout.md), [VerticalLayout](vertical-layout.md), [DockLayout](dock-layout.md),
  [StackLayout](stack-layout.md)
- [Харилцах цонх ба удирдлагын элементүүд](../09-dialogs-and-controls.md#байрлал)
