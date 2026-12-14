<!-- source: b17231b80132 -->
# Label

כיתוב ששייך לפקד שלידו: ה-`TLabel` של Turbo Vision. האות המסומנת שלו, או לחיצה עליו, מעבירה את המקלדת לפקד שה-`link` שלו מציין, והוא מודגש כל עוד לפקד הזה יש את המקלדת.

![שתי תוויות ליד שתי שורות קלט בתיבת דו-שיח](../../en/widgets/shots/label.svg)

## בסימון

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label

#: Ask for a user and a host.
LoginDialog(Dialog):
    modal_width: 40
    modal_height: 10
    title: "Log in"

    Label:
        x: 2
        y: 2
        width: 8
        text: "~U~ser"
        link: user

    InputLine:
        id: user
        x: 11
        y: 2
        anchors:
            right: 2

    Label:
        x: 2
        y: 4
        width: 8
        text: "~H~ost"
        link: host

    InputLine:
        id: host
        x: 11
        y: 4
        anchors:
            right: 2
```

`link` מקבל `id` מאותו מסמך. כיתוב והשורה שלו זה לצד זה הם דבר נפוץ מספיק כדי שיהיה לו ווידג'ט משלו: [Field](field.md).

## ב-Python

<!-- shot: 46x12 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label


def example() -> Dialog:
    dialog = Dialog(title="Log in", modal_width=40, modal_height=10)
    user = InputLine(parent=dialog, x=11, y=2, width=27, value="juris")
    host = InputLine(parent=dialog, x=11, y=4, width=27)
    Label(parent=dialog, x=2, y=2, width=8, text="~U~ser", link=user)
    Label(parent=dialog, x=2, y=4, width=8, text="~H~ost", link=host)
    return dialog
```

## מאפיינים

| מאפיין | ברירת מחדל | מה הוא |
|---|---|---|
| `text` | `""` | הכיתוב, עם רצף `~A~` אחד שמסמן את האות שמגיעה אליו. |
| `align` | `"left"` | `left`, `center` או `right`. |
| `link` | `None` | הפקד שהכיתוב הזה שייך לו; בסימון, `id` מאותו מסמך. |

## מקשים

| מקש | מה הוא עושה |
|---|---|
| Alt+letter | מעביר את המקלדת לפקד המקושר, כשהאות היא זו ש-`~` מסמן |

לחיצה על התווית עושה אותו דבר. התווית עצמה אף פעם לא מקבלת את המקלדת.

## ראו גם

- [`Label` בתיעוד הספרייה](../../../reference/navml/widgets/dialog/label/label.md#label)
- [Field](field.md), [StaticText](static-text.md), [InputLine](input-line.md)
- [תיבות דו-שיח ופקדים](../09-dialogs-and-controls.md)
