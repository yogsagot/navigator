<!-- source: ca0c83f4b971 -->
# StaticText

كتلة نص تلتف ولا تأخذ لوحة المفاتيح أبدا: `TStaticText` في Turbo Vision. فيها توضع كلمات مربع الحوار نفسه. أما العنوان الذي يخص عنصر تحكم ويضع التركيز عليه فهو [Label](label.md) بدلا منها.

![نص ثابت في مربع حوار: فقرة ملتفة وسطر في الوسط](../../en/widgets/shots/static-text.svg)

## في الترميز

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText

#: Say what the program is.
AboutDialog(Dialog):
    modal_width: 46
    modal_height: 12
    title: "About"
    buttons: "ok"

    StaticText:
        x: 2
        y: 2
        height: 3
        anchors:
            right: 2
        wrap: True
        text: "A two-panel file manager for POSIX terminals, in the manner of DOS Navigator."

    StaticText:
        x: 2
        y: 6
        anchors:
            right: 2
        align: "center"
        links: True
        text: "https://github.com/yogsagot/navigator"
```

`StaticText` بارتفاع صف واحد ما لم يُقَل غير ذلك: أعطه `height` للنص الملتف.

## في Python

<!-- shot: 52x14 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText


def example() -> Dialog:
    dialog = Dialog(title="About", buttons="ok", modal_width=46, modal_height=12)
    StaticText(parent=dialog, x=2, y=2, width=42, height=3, wrap=True,
               text="A two-panel file manager for POSIX terminals, in the manner of DOS Navigator.")
    StaticText(parent=dialog, x=2, y=6, width=42, align="center", links=True,
               text="https://github.com/yogsagot/navigator")
    return dialog
```

غيّر ما يقوله بإسناد `text`؛ فيعيد الرسم.

## الخصائص

| الخاصية | القيمة الافتراضية | ما هي |
|---|---|---|
| `text` | `""` | النص. وقد يحمل أسطرا جديدة ومقطع `~A~` واحدا يُرسم بلون الاختصار. |
| `align` | `"left"` | `left` أو `center` أو `right`، لكل سطر على حدة. |
| `wrap` | `False` | يكسر السطر الأطول من الويدجت إلى السطر التالي؛ وإن أُطفئ قُصّ السطر. |
| `links` | `False` | يكتب عنوان `http://` أو `https://` في النص رابطا تشعبيا تستطيع الطرفية فتحه. |

## انظر أيضا

- [`StaticText` في مرجع المكتبة](../../../reference/navml/widgets/dialog/static_text/static_text.md#statictext)
- [Label](label.md)، [Button](button.md)
- [مربعات الحوار وعناصر التحكم](../09-dialogs-and-controls.md)
