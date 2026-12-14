<!-- source: ca0c83f4b971 -->
# StaticText

גוש טקסט שנשבר לשורות ואף פעם לא מקבל את המקלדת: `TStaticText` של Turbo Vision. המילים של תיבת הדו-שיח עצמה נכנסות לתוכו. כיתוב ששייך לפקד ומעביר אליו את המיקוד הוא [Label](label.md).

![טקסט סטטי בתיבת דו-שיח: פסקה שנשברה לשורות ושורה ממורכזת](../../en/widgets/shots/static-text.svg)

## בסימון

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

`StaticText` הוא בגובה שורה אחת אלא אם נאמר אחרת: תנו לו `height` לטקסט שנשבר לשורות.

## ב-Python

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

משנים את מה שהוא אומר בהשמה ל-`text`; הוא מצויר מחדש.

## מאפיינים

| מאפיין | ברירת מחדל | מה הוא |
|---|---|---|
| `text` | `""` | הטקסט. הוא יכול להכיל ירידות שורה וקטע `~A~` אחד, שמצויר בצבע קיצור הדרך. |
| `align` | `"left"` | `left`, `center` או `right`, לכל שורה בנפרד. |
| `wrap` | `False` | שובר שורה ארוכה מהווידג'ט אל השורה הבאה; כשכבוי, השורה נחתכת. |
| `links` | `False` | כותב כתובת `http://` או `https://` שבטקסט כקישור שהמסוף יכול לפתוח. |

## ראו גם

- [`StaticText` בתיעוד הספרייה](../../../reference/navml/widgets/dialog/static_text/static_text.md#statictext)
- [Label](label.md), [Button](button.md)
- [תיבות דו-שיח ופקדים](../09-dialogs-and-controls.md)
