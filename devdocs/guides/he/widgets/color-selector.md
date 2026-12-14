<!-- source: 54ae5f94b021 -->
# ColorSelector

רשת של ארבע על ארבע עם שישה-עשר הצבעים של ה-PC, שאחד מהם נבחר: ה-`TColorSelector` של Turbo Vision. השותף שלו, `ColorDisplay`, מראה דוגמת טקסט בצבעים הנבחרים. *אפשרויות > צבעים* ב-Navigator בנוי מהם.

![בורר צבע חזית ובורר צבע רקע עם דוגמת טקסט בזוג הצבעים שנבחר](../../en/widgets/shots/color-selector.svg)

## בסימון

`color` הוא אינדקס ב-`COLORS`, שישה-עשר השמות בסדר של בית התכונות (attribute byte). `ColorDisplay` שמקושר לשני בוררים עוקב אחריהם כשהם משתנים:

```nml
from navkit.style import Style
from navkit.stylesheet import COLOR_NAMES
from navml.widgets.dialog.color_selector import COLORS, ColorDisplay, ColorSelector
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label

#: Pick a pair of colours.
ColoursDialog(Dialog):
    modal_width: 36
    modal_height: 14
    title: "Colours"

    Label:
        x: 2
        y: 2
        width: 12
        text: "~F~oreground"
        link: fore

    ColorSelector:
        id: fore
        x: 2
        y: 3
        width: 12
        height: 4
        color: 14

    Label:
        x: 18
        y: 2
        width: 12
        text: "~B~ackground"
        link: back

    ColorSelector:
        id: back
        x: 18
        y: 3
        width: 12
        height: 4
        color: 1

    ColorDisplay:
        x: 2
        y: 8
        width: 28
        height: 1
        sample: Style(fg=COLOR_NAMES[COLORS[max(0, fore.color)]], bg=COLOR_NAMES[COLORS[max(0, back.color)]])
```

## ב-Python

<!-- shot: 42x16 -->
```python
from navkit.reactive import bind
from navkit.style import Style
from navkit.stylesheet import COLOR_NAMES
from navml.widgets.dialog.color_selector import COLORS, ColorDisplay, ColorSelector
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label


def example() -> Dialog:
    dialog = Dialog(title="Colours", modal_width=36, modal_height=14)
    fore = ColorSelector(parent=dialog, x=2, y=3, width=12, height=4, color=COLORS.index("yellow"))
    back = ColorSelector(parent=dialog, x=18, y=3, width=12, height=4, color=COLORS.index("blue"))
    Label(parent=dialog, x=2, y=2, width=12, text="~F~oreground", link=fore)
    Label(parent=dialog, x=18, y=2, width=12, text="~B~ackground", link=back)
    sample = ColorDisplay(parent=dialog, x=2, y=8, width=28, height=1)
    sample.sample = bind(lambda _: Style(fg=COLOR_NAMES[COLORS[max(0, fore.color)]],
                                          bg=COLOR_NAMES[COLORS[max(0, back.color)]]))
    return dialog
```

בורר הוא ברוחב שתים-עשרה עמודות (ארבעה תאים של שלוש) ובגובה ארבע שורות. `choose(index)` הוא מה שמקש או לחיצה עושים; `color` הוא `-1` כשמה שהקוד הקורא מחזיק אינו אף אחד משישה-עשר הצבעים, ואז אף תא אינו מסומן.

## מאפיינים

| ווידג'ט | מאפיין | ברירת מחדל | מה הוא |
|---|---|---|---|
| `ColorSelector` | `color` | `-1` | האינדקס של הצבע הנבחר ב-`COLORS`, או `-1` כשאין. |
| `ColorDisplay` | `sample` | `Style()` | הסגנון שבו הדוגמה מצוירת. |
| `ColorDisplay` | `text` | `" Text "` | מה שמוצג, חוזר לאורך התצוגה (מתורגם). |

הצבעים מצוירים לפי שם, כך ש-`blue` הוא מה שהמסוף, או פלטה מקובעת, מצייר בתור כחול. `ColorDisplay` אף פעם לא מקבל את המקלדת.

## מקשים

| מקש | מה הוא עושה |
|---|---|
| Left, Right | הצבע הקודם או הבא, במעגל |
| Up, Down | שורה למעלה או למטה; מעבר לקצה עובר לעמודה הבאה, כך שמקש מוחזק עובר על כל הצבעים |

לחיצה בוחרת את התא שמתחת למצביע; ריחוף מעל תא מראה את שם הצבע.

## ראו גם

- [`ColorSelector` בתיעוד הספרייה](../../../reference/navml/widgets/dialog/color_selector/color_selector.md#colorselector)
- [RadioButtons](radio-buttons.md), [Control](control.md)
- [גיליונות סגנונות](../06-stylesheets.md)
