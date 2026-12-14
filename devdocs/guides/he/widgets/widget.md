<!-- source: c7cb46934b2d -->
# Widget

מחלקת הבסיס של navkit, שכל מה שעל המסך הוא מופע שלה: מלבן בתוך ההורה שלו, עם ילדים, סגנון מגיליון הסגנונות, ו-`render` שמצייר אותו. ווידג'ט משלכם הוא תת-מחלקה שמכריזה על המצב שלה כשדות `reactive` ומציירת אותם; כל דבר שמשנה אחד מהם מצייר אותו מחדש.

![שלושה מדי רמה שמצויירים על ידי ווידג'ט משלהם: CPU, Memory ו-Disk](../../en/widgets/shots/widget.svg)

## בסימון

מסמך שלשורש שלו אין מחלקת בסיס, `Name:`, נגזר מ-`Widget`. סימון בונה ווידג'ט מווידג'טים אחרים; ווידג'ט שמצייר את עצמו עושה זאת ב-`render` של החצי הכתוב ביד שלו.

```nml
from navml.widgets.dialog.static_text import StaticText

#: A status line: a message on the left, the time on the right.
StatusLine:
    class default_height: 1

    #: What it says.
    property message: ""
    #: The time, as it is shown.
    property clock: "12:00"

    style:
        fg: black
        bg: cyan

    StaticText:
        x: 1
        width: max(0, parent.width - 8)
        height: 1
        text: root.message

    StaticText:
        x: max(0, parent.width - 6)
        width: 5
        height: 1
        text: root.clock
```

## ב-Python

<!-- shot: 32x3 -->
```python
from navkit.reactive import reactive
from navkit.screen import Surface
from navkit.widget import Widget


class Level(Widget):
    """A caption and how full something is, as a bar."""

    caption: str = reactive("")
    value: int = reactive(0)          # out of 100

    #: The filled part of the bar, for a sheet to colour apart.
    parts = ("bar",)
    #: One row, unless whoever places it says more.
    default_height = 1

    def render(self, surface: Surface) -> None:
        room = max(0, self.width - 14)
        filled = room * min(100, max(0, self.value)) // 100
        surface.fill(0, 0, self.width, self.height, " ", self.style)
        surface.draw_text(0, 0, self.caption, self.style, 8)
        surface.fill(8, 0, filled, 1, "█", self.part_style("bar"))
        surface.fill(8 + filled, 0, room - filled, 1, "·", self.style)
        surface.draw_text(self.width - 5, 0, f"{self.value:3d}%", self.style)


def example() -> Widget:
    board = Widget()
    for row, (caption, value) in enumerate((("CPU", 37), ("Memory", 64), ("Disk", 91))):
        level = Level(parent=board)
        level.caption, level.value = caption, value
        level.pin_rect(0, row, 32, 1)
    return board
```

תת-מחלקה פשוטה של `Widget` מקבלת רק את מילות המפתח של הבסיס (גאומטריה, `parent`, `inline_style`): לשדות הריאקטיביים שלה מבצעים השמה אחרי שהיא נוצרה. רכיב סימון, וגם [Control](control.md), מקבלים גם את השדות שלהם כמילות מפתח. `Widget` פשוט פורס את הילדים שלו לגודל שלו עצמו אלא אם צד מקושר: `pin_rect` מקשר את כל הארבעה.

גיליון סגנונות מעצב את המחלקה החדשה לפי שמה, ואת החלקים שלה אחרי `::`:

```nss
Level            { fg: white; bg: blue }
Level::bar       { fg: yellow }
```

טקסט מצויר עם `draw_text` או `draw_runs`, אף פעם לא תא אחרי תא, כדי שעברית וערבית ייצאו בסדר הנכון.

## במה תת-מחלקה משתמשת

| שם | מה הוא |
|---|---|
| `x`, `y`, `width`, `height` | המקום שלו בהורה. קשרו אותם (`bind(lambda w: ...)`, `pin_rect`, `pin_edges`, `fill_parent`) כדי לשמור עליהם. |
| `visible` | האם הוא והילדים שלו מצוירים ונגישים. |
| `can_focus` | האם הוא מקבל את המקלדת; `focus()` נותן לו אותה. |
| `tooltip` | מה שמוצג כשהעכבר נח עליו; `tooltip_at(x, y)` לווידג'ט שמצייר כמה דברים. |
| `inline_style`, `merge_style()` | ההכרזות שלו עצמו, מעל אלה של הגיליון. `style` מחושב משניהם. |
| `parts`, `part_style(name, **states)` | החלקים שהוא מצייר במראה משלהם, ואיך כל אחד נראה במצב מסוים. |
| `default_height` | הגובה שלו כשלא ניתן גובה. |
| `render(surface)` | מצייר אותו, בקואורדינטות שלו. |
| `mounted()`, `unmounting()` | כשהוא מצטרף לעץ חי ועוזב אותו: כאן אפקטים וטיימרים מתחילים ונעצרים. |
| `on_key`, `on_mouse_click`, `on_<event>` | מטפלים, כולם `async`; `True` פירושו שהאירוע טופל. |
| `keys` | טבלת מקשים, `{"ctrl+s": Save}`. |
| `add(child)`, `remove(child)` | הילדים שלו. |
| `emit(event)` | מעלה אירוע אליו ואל אבותיו הקדמונים. |

## ראו גם

- [`Widget` בתיעוד הספרייה](../../../reference/navkit/widget.md#widget)
- [Control](control.md), הבסיס של כל מה שתיבת דו-שיח יכולה למקד
- [ווידג'טים מ-Python](../11-widgets-from-python.md) ו[גיליונות סגנונות](../06-stylesheets.md)
