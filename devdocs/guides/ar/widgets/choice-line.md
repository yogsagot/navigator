<!-- source: ff1567019586 -->
# ChoiceLine

سطر يُختار فيه ولا يُكتب فيه أبدا: نصه لا يأتي إلا من قائمة ثابتة، يُسقطها الزر `▐↓▌` الذي بجانبه. وهو يبدو ويأخذ التركيز كما يفعل [InputLine](input-line.md)، فلا يمكن أن يقع خطأ في الكتابة. وأكثر مربعات الحوار تستخدمه عبر [ChoiceField](choice-field.md)، الذي يضيف العنوان والزر.

![سطر اختيار يحمل "root"، مع زر الإسقاط الخاص به](../../en/widgets/shots/choice-line.svg)

## في الترميز

القائمة ملك الزر، وهو `History` أُعطي `choices` ورُبط بالسطر:

```nml
from navml.widgets.dialog.choice_line import ChoiceLine
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.history import History
from navml.widgets.dialog.label import Label

#: Give a file to another user.
OwnerDialog(Dialog):
    modal_width: 40
    modal_height: 8
    title: "Owner"

    Label:
        x: 2
        y: 2
        width: 8
        text: "~O~wner"
        link: owner

    ChoiceLine:
        id: owner
        x: 11
        y: 2
        width: 24

    History:
        x: 35
        y: 2
        width: 3
        height: 1
        link: owner
        choices: ["root", "daemon", "www-data", "nobody"]
```

## في Python

<!-- shot: 46x10 -->
```python
from navml.widgets.dialog.choice_line import ChoiceLine
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.history import History
from navml.widgets.dialog.label import Label


def example() -> Dialog:
    dialog = Dialog(title="Owner", modal_width=40, modal_height=8)
    owner = ChoiceLine(parent=dialog, x=11, y=2, width=24, value="root")
    History(parent=dialog, x=35, y=2, width=3, height=1, link=owner,
            choices=["root", "daemon", "www-data", "nobody"])
    Label(parent=dialog, x=2, y=2, width=8, text="~O~wner", link=owner)
    return dialog
```

`owner.drop()` يُسقط القائمة من الشيفرة؛ و`owner.value` هو الاختيار.

## الخصائص

لا يضيف `ChoiceLine` أي خاصية إلى خصائص [InputLine](input-line.md): `value` هو النص، وهو أحد `choices` الخاصة بالزر أو ما ضُبط عليه في البداية. والقائمة هي `choices` الخاصة بـ`History` المربوط.

## المفاتيح

| المفتاح | ما يفعله |
|---|---|
| أي مفتاح غير ما يلي، بما فيها Enter | إسقاط القائمة؛ والمفتاح القابل للطباعة يبدأ البحث فيها أيضا، فتصل `ro` إلى `root` |
| Tab، Shift+Tab، Esc، Alt+حرف | تُترك لمربع الحوار |
| Up، Down | تُترك لمربع الحوار |

النقرة تُسقط القائمة أيضا؛ واللصق مرفوض. وفي القائمة المُسقطة يأخذ Enter أو النقر المزدوج المُدخل، ويترك Esc السطر كما كان.

## انظر أيضا

- [`ChoiceLine` في مرجع المكتبة](../../../reference/navml/widgets/dialog/choice_line/choice_line.md#choiceline)
- [ChoiceField](choice-field.md)، [HistoryList](history-list.md)، [DropDown](drop-down.md)
- [مربعات الحوار وعناصر التحكم](../09-dialogs-and-controls.md)
