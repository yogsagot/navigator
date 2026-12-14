<!-- source: 61af99a2ba22 -->
# VerticalLayout

الأبناء واحد تحت الآخر، من الأعلى إلى الأسفل، وكل منهم بعرض التخطيط. يحسب التخطيط ارتفاع كل ابن، فلا يأخذ أبناؤه `y` ولا `height` ولا `anchors`: بل يطلب كل منهم مساحته بتلميحَي النمط `basis` و`grow`. ولا يرسم التخطيط شيئا بنفسه.

![عمود من أسطر إدخال ذات تسميات وتحته صف من الأزرار](../../en/widgets/shots/vertical-layout.svg)

## في الترميز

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

لكل ابن basis ثابت و`grow: 0` إلا التسمية الفارغة، التي تأخذ ما تبقى: اجعل مربع الحوار أطول فتبقى الأزرار في أسفله. والتخطيط داخل التخطيط هو طريقة بناء المربع من صفوف وأعمدة.

## في Python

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

## الخصائص

| الخاصية | القيمة الافتراضية | ما هي |
|---|---|---|
| `spacing` | `0` | الصفوف الفارغة بين ابنين ظاهرين. |
| `justify` | `"start"` | `start` أو `center` أو `end`: أين يقع الأبناء حين لا يكبر أحد منهم ولا يملؤون العمود. |

يحمل كل ابن تلميحَي نمط يقرؤهما التخطيط:

| التلميح | القيمة الافتراضية | ما هو |
|---|---|---|
| `basis` | `0` | الصفوف التي يطلبها الابن، وتُمنح أولا، بالترتيب. |
| `grow` | `1` | وزنه فيما يتبقى بعد منح كل basis؛ و`0` يبقيه عند الـbasis الخاص به. |

الابن المخفي لا ينال مساحة ولا تباعدا، فإخفاء أحدهم يسد الفجوة. والابن الذي لم يبق له أي صف يُقصَر على لا شيء بدلا من أن يضغط ما قبله.

## انظر أيضا

- [`VerticalLayout` في مرجع المكتبة](../../../reference/navml/widgets/layout/vertical_layout/vertical_layout.md#verticallayout)
- [HorizontalLayout](horizontal-layout.md)، [GridLayout](grid-layout.md)، [DockLayout](dock-layout.md)، [StackLayout](stack-layout.md)
- [مربعات الحوار وعناصر التحكم](../09-dialogs-and-controls.md#التخطيطات)
