<!-- source: 579f523063ca -->
# GridLayout

أبناء في خلايا متساوية، بعدد ثابت من الأعمدة عرضا، تُملأ صفا بعد صف. لا يرسم شيئا بنفسه: يضع أبناءه فحسب، ولذلك يظهر هنا حاملا لوحة أزرار في مربع حوار.

![مربع حوار فيه تسعة أزرار في شبكة ثلاثة في ثلاثة](../../en/widgets/shots/grid-layout.svg)

## في الترميز

لا يأخذ الأبناء `x` ولا `y` ولا حجما: يعطي التخطيط كل واحد منهم خلية. أما التخطيط نفسه فيوضع كأي ابن آخر لمربع الحوار.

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

## في Python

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

الابن الذي يُضاف لاحقا (`keys.add(...)`) أو الذي يُخفى (`button.visible = False`) يعيد ترتيب البقية: الابن المخفي لا يأخذ خلية.

## الخصائص

| الخاصية | القيمة الافتراضية | ما هي |
|---|---|---|
| `columns` | `1` | عدد الخلايا في الصف. وعدد الصفوف بقدر ما يحتاجه الأبناء المرئيون. |
| `spacing` | `0` | خلايا فارغة بين كل عمودين، وبين كل صفين. |

كل عمود بعرض الآخر، وكل صف بارتفاع الآخر؛ والخلايا التي تبقى من القسمة تذهب إلى الأعمدة والصفوف الأخيرة. لا يوجد امتداد على عدة خلايا ولا أحجام لكل عمود، ويُتجاهل تلميحا `basis` و`grow` لدى الأبناء.

## انظر أيضا

- [`GridLayout` في مرجع المكتبة](../../../reference/navml/widgets/layout/grid_layout/grid_layout.md#gridlayout)
- [HorizontalLayout](horizontal-layout.md)، [VerticalLayout](vertical-layout.md)، [DockLayout](dock-layout.md)، [StackLayout](stack-layout.md)
- [مربعات الحوار وعناصر التحكم](../09-dialogs-and-controls.md#التخطيطات)
