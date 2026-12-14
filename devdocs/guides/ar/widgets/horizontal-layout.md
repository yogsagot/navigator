<!-- source: c5561b764015 -->
# HorizontalLayout

الأبناء جنبا إلى جنب، من اليسار إلى اليمين، وكل منهم بارتفاع التخطيط. يحسب التخطيط عرض كل ابن، فلا يأخذ أبناؤه `x` ولا `width` ولا `anchors`: بل يطلب كل منهم مساحته بتلميحَي النمط `basis` و`grow`. ولا يرسم التخطيط شيئا بنفسه.

![صف بحث: تسمية، وسطر إدخال يأخذ الباقي، وزر](../../en/widgets/shots/horizontal-layout.svg)

## في الترميز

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

مُدَّ مربع الحوار فلا يكبر إلا سطر الإدخال. والابن الذي لا يقول شيئا له `grow: 1` ويتقاسم ما تبقى بالتساوي مع إخوته. وقاعدة في ورقة الأنماط تقول ذلك لصنف كامل دفعة واحدة: `Dialog Button { basis: 10; grow: 0 }`.

كل ابن بارتفاع التخطيط. والصف بارتفاع سطر واحد، لذلك الزر `flat`، لأن ظل الزر يحتاج إلى صف ثان.

## في Python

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

على ويدجت مبني بالفعل، يضيف `merge_style({"basis": 10, "grow": 0})` التلميحين إلى ما لديه.

## الخصائص

| الخاصية | القيمة الافتراضية | ما هي |
|---|---|---|
| `spacing` | `0` | الخلايا الفارغة بين ابنين ظاهرين. |
| `justify` | `"start"` | `start` أو `center` أو `end`: أين يقع الأبناء حين لا يكبر أحد منهم ولا يملؤون الصف. |

يحمل كل ابن تلميحَي نمط يقرؤهما التخطيط:

| التلميح | القيمة الافتراضية | ما هو |
|---|---|---|
| `basis` | `0` | الخلايا التي يطلبها الابن، وتُمنح أولا، بالترتيب. |
| `grow` | `1` | وزنه فيما يتبقى بعد منح كل basis؛ و`0` يبقيه عند الـbasis الخاص به. |

الابن المخفي لا ينال مساحة ولا تباعدا. وإعادة تنميط ابن أو إخفاؤه يرتب الباقين من جديد.

## انظر أيضا

- [`HorizontalLayout` في مرجع المكتبة](../../../reference/navml/widgets/layout/horizontal_layout/horizontal_layout.md#horizontallayout)
- [VerticalLayout](vertical-layout.md)، [GridLayout](grid-layout.md)، [DockLayout](dock-layout.md)، [Field](field.md)
- [مربعات الحوار وعناصر التحكم](../09-dialogs-and-controls.md#التخطيطات)
