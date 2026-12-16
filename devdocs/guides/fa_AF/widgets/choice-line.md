<!-- source: ff1567019586 -->
# ChoiceLine

خطی که در آن انتخاب می‌شود و هرگز در آن تایپ نمی‌شود: متنش فقط می‌تواند از یک فهرست ثابت بیاید که دکمهٔ `▐↓▌`
کنارش آن را باز می‌کند. ظاهر آن و گرفتن فوکوسش مانند یک [InputLine](input-line.md) است، پس اشتباه تایپی پیش
نمی‌آید. بیشتر کادرهای گفتگو آن را از راه [ChoiceField](choice-field.md) به کار می‌برند که عنوان و دکمه را
می‌افزاید.

![یک خط انتخاب که «root» را دارد، با دکمهٔ باز کردن فهرستش](../../en/widgets/shots/choice-line.svg)

## در نشانه‌گذاری

فهرست از آنِ دکمه است، یک `History` که `choices` به آن داده شده و به خط پیوند خورده است:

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

## در Python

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

`owner.drop()` فهرست را از کد باز می‌کند؛ `owner.value` گزینهٔ انتخاب‌شده است.

## ویژگی‌ها

`ChoiceLine` هیچ ویژگی‌ای به ویژگی‌های [InputLine](input-line.md) نمی‌افزاید: `value` متن است، یکی از
`choices` دکمه یا آنچه با آن مقداردهی شده است. فهرست همان `choices` آن `History` پیوندخورده است.

## کلیدها

| کلید | کار آن |
|---|---|
| هر کلیدی جز کلیدهای زیر، از جمله Enter | باز کردن فهرست؛ یک کلید چاپی جستجوی آن را هم آغاز می‌کند، پس `ro` روی `root` می‌نشیند |
| Tab، Shift+Tab، Esc، Alt+حرف | به کادر گفتگو واگذار می‌شود |
| Up، Down | به کادر گفتگو واگذار می‌شود |

یک کلیک هم فهرست را باز می‌کند؛ چسباندن پذیرفته نمی‌شود. در فهرست بازشده، Enter یا دوبار کلیک مدخل را برمی‌دارد و
Esc خط را همان‌گونه که بود رها می‌کند.

## همچنین ببینید

- [`ChoiceLine` در مرجع کتابخانه](../../../reference/navml/widgets/dialog/choice_line/choice_line.md#choiceline)
- [ChoiceField](choice-field.md)، [HistoryList](history-list.md)، [DropDown](drop-down.md)
- [کادرهای گفتگو و کنترل‌ها](../09-dialogs-and-controls.md)
