<!-- source: 42c4982f6bf9 -->
# Field

כותרת והשורה שהיא נותנת לה שם, זו לצד זו, עם כפתור `▐↓▌` אופציונלי שפותח את השורות שהוקלדו קודם: [Label](label.md), [InputLine](input-line.md) וכפתור [History](history-list.md) בשורה אחת. כך רוב תיבות הדו-שיח מבקשות שורת טקסט אחת.

![שני שדות בתיבת דו-שיח, לראשון כפתור היסטוריה](../../en/widgets/shots/field.svg)

## בסימון

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field

#: Connect to a server.
ConnectDialog(Dialog):
    modal_width: 50
    modal_height: 11
    title: "Connect"

    Field:
        id: host
        y: 2
        anchors:
            left: 2
            right: 2
        label_text: "~H~ost"
        label_width: 8
        history_id: "connect_host"

    Field:
        id: user
        y: 4
        anchors:
            left: 2
            right: 2
        label_text: "~U~ser"
        label_width: 8
```

שדה הוא בגובה שורה אחת; אל תכתבו `height: 1`. שורות שהוקלדו בשדות בעלי אותו `history_id` מוצעות בכולם; OK רושם את השורה, Cancel אינו רושם.

## ב-Python

<!-- shot: 56x13 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field


def example() -> Dialog:
    dialog = Dialog(title="Connect", modal_width=50, modal_height=11)
    host = Field(parent=dialog, x=2, y=2, width=46, label_text="~H~ost", label_width=8,
                 history_id="connect_host")
    host.value = "example.org"
    user = Field(parent=dialog, x=2, y=4, width=46, label_text="~U~ser", label_width=8)
    user.choices = ["root", "juris"]          # a fixed list instead of a history
    return dialog
```

`value` מגיע אל השורה שבפנים (`field.entry.value`) בשני הכיוונים; קראו אותו מתוך `accept()`.

## מאפיינים

| מאפיין | ברירת מחדל | מה הוא |
|---|---|---|
| `value` | `""` | הטקסט בשורה (כינוי ל-`entry.value`). |
| `label_text` | `""` | הכותרת, עם רצף `~A~` אחד. |
| `label_width` | `12` | העמודות שהכותרת תופסת לפני שהשורה מתחילה. |
| `history_id` | `""` | ההיסטוריה שהשורה זוכרת אליה; מתן שם מציג את הכפתור `▐↓▌`, שתופס שלוש עמודות. |
| `choices` | `[]` | רשימה קבועה שהכפתור פותח במקום היסטוריה. |
| `key` | `""` | מה השדה עורך, לפי שם, עבור עמוד שמאתחל ואוסף את השדות שלו. |

לחלקים שלו יש מזהים: `caption` (ה-`Label`), `entry` (ה-`InputLine`) ו-`history` (הכפתור).

## מקשים

| מקש | מה הוא עושה |
|---|---|
| Alt+אות | מעביר את המקלדת לשורה; האות היא זו שהכותרת מסמנת |
| Down | פותח את ההיסטוריה או את האפשרויות |

כל שאר המקשים הם של ה-[InputLine](input-line.md).

## ראו גם

- [`Field` בתיעוד הספרייה](../../../reference/navml/widgets/dialog/field/field.md#field)
- [InputLine](input-line.md), [Label](label.md), [HistoryList](history-list.md), [MaskedField](masked-field.md)
- [תיבות דו-שיח ופקדים](../09-dialogs-and-controls.md)
