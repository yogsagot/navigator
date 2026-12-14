<!-- source: 36b89890519f -->
# MaskedField

כותרת ו-[MaskedLine](masked-line.md) זו לצד זו: ספרות במקומות קבועים, ותו לא. הצורה של [Field](field.md), בלי כפתור ההיסטוריה.

![שדה עם מסכה בתיבת דו-שיח, שמחזיק שעה](../../en/widgets/shots/masked-field.svg)

## בסימון

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.masked_field import MaskedField

#: When to start.
StartDialog(Dialog):
    modal_width: 36
    modal_height: 9
    title: "Start"

    MaskedField:
        id: when
        y: 2
        anchors:
            left: 2
            right: 2
        label_text: "~A~t"
        label_width: 6
        mask: "99:99"
```

## ב-Python

<!-- shot: 42x11 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.masked_field import MaskedField


def example() -> Dialog:
    dialog = Dialog(title="Start", modal_width=36, modal_height=9)
    when = MaskedField(parent=dialog, x=2, y=2, width=13, label_text="~A~t", label_width=6, mask="99:99")
    when.value = "23:59"
    return dialog
```

`value` מגיע אל השורה שבפנים (`field.entry.value`) בשני הכיוונים.

## מאפיינים

| מאפיין | ברירת מחדל | מה הוא |
|---|---|---|
| `value` | `""` | הטקסט בשורה (כינוי ל-`entry.value`). |
| `label_text` | `""` | הכותרת, עם רצף `~A~` אחד. |
| `label_width` | `12` | העמודות שהכותרת תופסת לפני שהשורה מתחילה. |
| `mask` | `""` | הצורה: `9` הוא מקום של ספרה, כל דבר אחר הוא תו קבוע. |
| `base` | `10` | אילו ספרות מקום מקבל, מ-`0` עד `base - 1`. |
| `page_keys` | `True` | האם PgUp ו-PgDn מזיזים את השורה בעשרה, או מועברים הלאה החוצה. |
| `key` | `""` | מה השדה עורך, לפי שם, עבור עמוד שמאתחל ואוסף את השדות שלו. |

לחלקים שלו יש מזהים: `caption` (ה-`Label`) ו-`entry` (ה-`MaskedLine`).

## מקשים

Alt+אות מעביר את המקלדת לשורה; כל שאר המקשים הם של ה-[MaskedLine](masked-line.md).

## ראו גם

- [`MaskedField` בתיעוד הספרייה](../../../reference/navml/widgets/dialog/masked_field/masked_field.md#maskedfield)
- [MaskedLine](masked-line.md), [Field](field.md), [DateField](date-field.md), [TimeField](time-field.md)
- [תיבות דו-שיח ופקדים](../09-dialogs-and-controls.md)
