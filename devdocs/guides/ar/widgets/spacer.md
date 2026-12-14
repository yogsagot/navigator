<!-- source: 150e2eb92d86 -->
# Spacer

فراغ: ويدجت يملأ مساحته بخلفيته ولا شيء غير ذلك. وفي التخطيط يأخذ المساحة المتبقية، فيُبعد جيرانه بعضهم عن بعض. وهنا يُبقي *Help* على يسار صف من الأزرار، و*OK* و*Cancel* على اليمين.

![مربع حوار أزراره متباعدة: Help على اليسار، وOK وCancel على اليمين](../../en/widgets/shots/spacer.svg)

## في الترميز

تطلب الأزرار عرضها (`basis`) ولا حصة لها من الباقي (`grow: 0`)؛ والفاصل لا يقول شيئا، فيتمدد.

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.layout.horizontal_layout import HorizontalLayout
from navml.widgets.spacer import Spacer

#: Buttons of its own, apart.
SaveDialog(Dialog):
    modal_width: 50
    modal_height: 8
    title: "Save"
    buttons: "none"

    StaticText:
        x: 2
        y: 2
        width: 46
        text: "Save the changes to readme.txt?"

    HorizontalLayout:
        x: 2
        y: 4
        width: 46
        height: 2
        spacing: 1

        Button:
            text: "~H~elp"
            style:
                basis: 10
                grow: 0
        Spacer:
        Button:
            text: "~O~K"
            default: True
            style:
                basis: 10
                grow: 0
        Button:
            text: "~C~ancel"
            style:
                basis: 10
                grow: 0
```

## في Python

<!-- shot: 56x10 -->
```python
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.layout.horizontal_layout import HorizontalLayout
from navml.widgets.spacer import Spacer


def example() -> Dialog:
    dialog = Dialog(title="Save", buttons="none", modal_width=50, modal_height=8)
    StaticText(parent=dialog, x=2, y=2, width=46, text="Save the changes to readme.txt?")
    row = HorizontalLayout(parent=dialog, x=2, y=4, width=46, height=2, spacing=1)
    for caption in ("~H~elp", None, "~O~K", "~C~ancel"):
        if caption is None:
            Spacer(parent=row)                       # grows: the room between
        else:
            button = Button(caption, parent=row, default=caption == "~O~K")
            button.merge_style({"basis": 10, "grow": 0})
    return dialog
```

## الخصائص

لا خصائص خاصة به. يُرسم بخلفية نمطه المحسوم، فتستطيع قاعدة في ورقة الأنماط أو `inline_style` تلوينه؛ وفي التخطيط يأخذ التلميحين `basis` و`grow` اللذين يأخذهما أي ابن (`grow` قيمته 1 ما لم يُذكر غير ذلك).

`Spacer` مكتوب بـ Python وحدها: صنف فرعي عادي من `Widget` له `render`، بلا نصف ترميز. هو أصغر مثال على مكوّن ليس إلا Python.

## انظر أيضا

- [`Spacer` في مرجع المكتبة](../../../reference/navml/widgets/spacer/spacer.md#spacer)
- [HorizontalLayout](horizontal-layout.md)، [VerticalLayout](vertical-layout.md)، [ButtonRow](button-row.md)
- [المكوّنات](../08-components.md)
