<!-- source: 0c7682ce2495 -->
# OptionStrip

שורה של אפשרויות של חלון, כל אחת תווית קצרה בסוגריים, מוארת כשהיא פעילה ומתחלפת בלחיצה, כמו אלה של העורך והמציג במסגרת התחתונה שלהם: `═[↩]═[¶]═`. כל פריט הוא פקודה: האם הוא מואר זו תשובת ה-`checks` של הפקודה, והאם הוא אפור זו תשובת ה-`enables` שלה, כך שהרצועה והתפריטים לעולם אינם חלוקים.

![חלון עם רצועת אפשרויות על המסגרת התחתונה שלו, Wrap מואר ו-Hidden לא](../../en/widgets/shots/option-strip.svg)

## בסימון

```nml
from navml.widgets.option_strip import OptionStrip
from navml.widgets.window import Window

#: A window with its options on the bottom frame, right-aligned.
NotesWindow(Window):
    title: "Notes"

    OptionStrip:
        id: options
        target: root
        room: max(0, parent.width - 6)
        width: self.used_width
        height: 1
        anchors:
            right: 3
            bottom: 0
```

הפריטים הם `OptionItem`ים, שהתוויות שלהם הן פונקציות (callables), ולכן הם ניתנים מהחצי הכתוב ביד, אחרי הבנאי: `self.options.items = (OptionItem(ToggleWrap, lambda: "Wrap"), ...)`.

## ב-Python

<!-- shot: 40x9 -->
```python
from navkit.commands import Command
from navkit.reactive import bind, reactive
from navml.widgets.option_strip import OptionItem, OptionStrip
from navml.widgets.window import Window


class ToggleWrap(Command):
    title = "Wrap lines"


class ToggleHidden(Command):
    title = "Show hidden characters"


class Notes(Window):
    keys = {"ctrl+w": ToggleWrap}

    wrap: bool = reactive(True)
    hidden: bool = reactive(False)

    def checks(self, command):
        if isinstance(command, ToggleWrap):
            return self.wrap
        if isinstance(command, ToggleHidden):
            return self.hidden
        return super().checks(command)

    async def on_toggle_wrap(self, command) -> bool:
        self.wrap = not self.wrap
        return True

    async def on_toggle_hidden(self, command) -> bool:
        self.hidden = not self.hidden
        return True


def example() -> Notes:
    notes = Notes(title="Notes", x=2, y=1, width=36, height=7)
    strip = OptionStrip(parent=notes)
    strip.target = notes
    strip.items = (
        OptionItem(ToggleWrap, lambda: "Wrap", tooltip=lambda: "Wrap long lines"),
        OptionItem(ToggleHidden, lambda: "Hidden", tooltip=lambda: "Show tabs and line ends"),
    )
    strip.room = bind(lambda s: max(0, s.parent.width - 6))
    strip.width = bind(lambda s: s.used_width)
    strip.height = 1
    strip.x = bind(lambda s: s.parent.width - s.width - 3)
    strip.y = bind(lambda s: s.parent.height - 1)
    return notes
```

הרצועה מציירת רק את הפריטים שלה, שום דבר ביניהם, כך שעל מסגרת הקו של המסגרת עצמה נראה דרכה. היא לוקחת את הצבעים של מה שהיא יושבת בו; בגיליון הסגנונות של הספרייה אין כלל שמבדיל פריט מואר מהשאר, ולכן תנו לה כלל כזה במקום שבו היא יושבת:

```nss
Notes OptionStrip::item:checked   { reverse: true }
Notes OptionStrip::item:disabled  { dim: true }
```

Ctrl+W (המקש של החלון) ולחיצה על `[Wrap]` מריצים את אותה פקודה, והרצועה מוארת לפי אותה תשובה; אין צורך להודיע לה דבר.

## מאפיינים

| מאפיין | ברירת מחדל | מה הוא |
|---|---|---|
| `items` | `()` | ה-`OptionItem`ים, משמאל לימין. מוחלפים, לעולם אינם משתנים במקום. |
| `target` | `None` | של מי האפשרויות: הווידג'ט שהפקודה של לחיצה מתחילה ממנו, ושה-`checks` וה-`enables` שלו עונים. |
| `room` | `0` | העמודות שיש; פריטים שהיו חורגים ממנו נשמטים, האחרון ראשון. |
| `used_width` | מחושב | מה שהפריטים המוצגים תופסים, כדי לקשר אליו את `width`. |

`OptionItem(command, label, lit=None, tooltip=None)`:

| שדה | מה הוא |
|---|---|
| `command` | הפקודה שלחיצה מריצה, מחלקה או מופע. |
| `label` | פונקציה שנותנת את הטקסט שבין הסוגריים; `""` משמיט את הפריט לעת עתה. |
| `lit` | פונקציה שגוברת על ה-`checks` של הפקודה: מואר לפי ערך ולא לפי מתג. |
| `tooltip` | פונקציה שנותנת מהו הפריט; המקש שמוקצה לפקודה שלו נוסף אחריה. |

`option_label(word, (unicode, nerd), glyphs)` בוחרת סמל שדרגת הגליפים של המסוף יכולה לצייר, ואחרת את המילה. החלק `::item` מקבל את המצבים `:checked` (פעיל) ו-`:disabled` (הפקודה שלו אינה יכולה לרוץ).

## ראו גם

- [`OptionStrip` בתיעוד הספרייה](../../../reference/navml/widgets/option_strip/option_strip.md#optionstrip)
- [Window](window.md), שעל המסגרת שלו היא יושבת בדרך כלל
- [אירועים, פקודות ומקשים](../05-events-commands-keys.md) עבור `checks` ו-`enables`
