<!-- source: 312ba75240ee -->
# Cluster

מה שמשותף לעמודה של [תיבות סימון](check-boxes.md) ולעמודה של [כפתורי רדיו](radio-buttons.md), ה-`TCluster` של Turbo Vision: [Control](control.md) שמצייר בעצמו את הפריטים שלו, כל אחד כיתוב ולפניו סימן, עובר ביניהם בחצים ומגיב לאות של כל פריט. רשו ממנו תת-מחלקה לבחירה שיש לה כלל משלה; מה שהסימן של פריט מראה ומה ש-Space עושה לו הם כל ההבדל של תת-המחלקה.

![תיבת דו-שיח שבה אפשר לבחור שתי תוספות מתוך חמש; כשנבחרו שתיים, השאר אפורות](../../en/widgets/shots/cluster.svg)

## בסימון

תת-מחלקה שנכתבה ב-Python מוצבת בסימון כמו ה-clusters של הספרייה, ו-`items` מתורגמים כמו שלהם:

```nml
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog

#: Two of five, the cluster on this page's Python half standing in as CheckBoxes.
Toppings(Dialog):
    modal_width: 34
    modal_height: 12
    title: "Pizza"
    buttons: "ok"

    CheckBoxes:
        id: picks
        x: 3
        y: 2
        width: 28
        height: 5
        items: ["~C~heese", "~H~am", "~M~ushrooms", "~O~lives", "~P~ineapple"]
        value: 0b00101
```

ייבאו את המחלקה שלכם במקומה (`from myapp.picks import Picks`) ברגע שהיא נמצאת במודול משלה.

## ב-Python

<!-- shot: 40x14 -->
```python
from navkit.reactive import reactive
from navml.widgets.dialog.cluster import Cluster
from navml.widgets.dialog.dialog import Dialog


class Picks(Cluster):
    """Check boxes that allow at most `limit` ticks: the rest grey out once that many are."""

    limit: int = reactive(2)

    def chosen(self, index: int) -> bool:
        return bool(self.value >> index & 1)

    def count(self) -> int:
        return bin(self.value).count("1")

    def item_enabled(self, index: int) -> bool:
        return super().item_enabled(index) and (self.chosen(index) or self.count() < self.limit)

    def toggle(self, index: int) -> None:
        self.value ^= 1 << index


def example() -> Dialog:
    dialog = Dialog(title="Pizza", buttons="ok", modal_width=34, modal_height=12)
    Picks(parent=dialog, x=3, y=2, width=28, height=5, limit=2, value=0b00101,
          items=["~C~heese", "~H~am", "~M~ushrooms", "~O~lives", "~P~ineapple"])
    return dialog
```

מחלקת הבסיס עושה את השאר: החצים מדלגים על פריט אפור, לחיצה או אות לא בוחרות אותו, והסימנים באים מהמראה של היישום (`[X]`, `(•)` או תיבות). Cluster נמוך ממספר הפריטים שלו ממשיך לעמודה שנייה.

בורר טיפוס (type selector) מתאים לפי שם המחלקה לאורך כל ההיררכיה, כך ש-`Cluster::item:disabled` כבר צובע באפור את הפריטים שאי אפשר לבחור; את הצבעים שלה המחלקה נותנת בעצמה, כאן בצבעי ה-cluster של תיבת הדו-שיח:

```nss
Picks                   { fg: $dialog-cluster-normal-fg; bg: $dialog-cluster-normal-bg }
Picks::item:selected    { fg: $dialog-cluster-selected-fg; bg: $dialog-cluster-selected-bg }
Picks::shortcut         { fg: $dialog-cluster-shortcut-fg }
```

אם תרשו מ-`CheckBoxes` במקום זאת, תירשו גם את המראה שלה.

## מה תת-מחלקה דורסת

| מתודה | התשובה של מחלקת הבסיס | מה היא קובעת |
|---|---|---|
| `chosen(index)` | `False` | האם הפריט מסומן. |
| `toggle(index)` | כלום | מה Space, לחיצה או האות של הפריט עושים. |
| `mark_index(index)` | `1` אם נבחר, אחרת `0` | איזה מחמשת הסימנים הוא מראה: `[ ]`, `[X]`, `[?]`, `( )`, `(•)`. |
| `mark_states(index)` | `{"checked": chosen}` | המצבים שלפיהם מעוצב החלק `::mark`. |
| `item_enabled(index)` | הביט שלו ב-`enable_mask` | האם אפשר לבחור אותו. |

## מאפיינים

| מאפיין | ברירת מחדל | מה הוא |
|---|---|---|
| `items` | `[]` | הכיתובים, כל אחד עם `~letter~` אופציונלי. |
| `value` | `0` | מה שנבחר; המשמעות שלו נקבעת בתת-המחלקה (ביט לכל פריט, אינדקס). |
| `sel` | `0` | על איזה פריט נמצאת המקלדת. הזזה שלו איננה בחירה. |
| `enable_mask` | `-1` | ביט לכל פריט: ביט כבוי צובע אותו באפור. |
| `tooltips` | `[]` | אחד לכל פריט, במקביל ל-`items`; `""` חוזר ל-`tooltip` של ה-cluster. |
| `look` (style) | `auto` | הסימנים: `auto` הולך לפי היישום, או ערכה לפי שם. |

חלקים: `::item`, `::mark` ו-`::shortcut`, עם `:selected` (הפריט של המקלדת כשיש מיקוד) ו-`:disabled`. מקשים: Up/Down מזיזים, Left/Right מזיזים עמודה, Home/End, ו-Space מחליף מצב.

## ראו גם

- [`Cluster` בתיעוד הספרייה](../../../reference/navml/widgets/dialog/cluster/cluster.md#cluster)
- [CheckBoxes](check-boxes.md) ו-[RadioButtons](radio-buttons.md), השניים של הספרייה
- [Control](control.md), מחלקת הבסיס שלו
