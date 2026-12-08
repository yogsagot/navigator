<!-- source: 315cf2589486 -->
# גיליונות סגנונות

צבעים לעולם אינם נכתבים בקוד. ווידג'ט מצייר עם `self.style` או `self.part_style(...)`, וגיליון סגנונות `.nss` קובע מה הם. השפה בנויה כמו CSS: בוררים, סוגריים מסולסלים, ומפל לפי ספציפיות.

## גיליון

```nss
/* Variables first; a theme redefines them. */
$surface: blue;
$accent: light_cyan;

Panel { fg: $accent; bg: $surface }
Panel:focused { bold: true }
Panel::row:selected { fg: black; bg: cyan }
Panel:active::row:selected { bg: light_cyan }
Dialog Button.default { fg: white }
#clock { fg: yellow; bg: black }
MenuBar, KeyBar { fg: black; bg: cyan }
```

ההצהרות הן השדות של [`Style`](../../reference/navkit/style.md#style) -- `fg`, `bg`, `bold`, `dim`, `italic`, `underline`, `reverse`, `strike` -- או מאפיין שווידג'ט מצהיר עליו (להלן). הערכים הם ליטרלים:

| סוג | כתיב |
|---|---|
| צבע בעל שם | `black` ... `light_gray`, `dark_gray` ... `white` (שש-עשרה השמות של VGA) |
| אינדקס בפלטה | `0` עד `255` |
| צבע אמיתי (true colour) | `#0088ff`, `rgb(0, 136, 255)` |
| הצבע של המסוף עצמו | `default` (ב-`fg` וב-`bg`) |
| דגל | `true`, `false` |
| משתנה | `$name` |

מאפיין לא מוכר, ערך שאי אפשר לקרוא או משתנה שלא הוגדר הם שגיאה שמציינת את השורה.

## בוררים

| בורר | מתאים ל |
|---|---|
| `Panel` | ווידג'ט שהמחלקה שלו, או מחלקת בסיס שלו, נקראת `Panel` |
| `.default` | ווידג'ט שיש לו את המחלקה הזו ב-`classes` |
| `:focused` | ווידג'ט שהתכונה שלו בשם הזה אמיתית (`focused`, `focus_within`, `hovered`, `inert`, או כל תכונה ריאקטיבית שלכם) |
| `:not(.hidden)` | השלילה של בורר מורכב |
| `#clock` | ווידג'ט שה-`name` שלו הוא `clock` |
| `Panel::row` | *חלק* שהווידג'ט מצייר, לא ווידג'ט |
| `Dialog Button`, `Dialog > Button` | צאצא, ילד |

הספציפיות היא של CSS: שמות, אחר כך מחלקות ומצבים, אחר כך טיפוסים. בתיקו גובר הכלל שנטען מאוחר יותר. אין `!important`.

`#name` מתאים ל-[`Widget.name`](../../reference/navkit/widget.md#widgetname) הריאקטיבי, לא ל-`id` של הסימון. ווידג'ט שכלל מציין בשמו צריך `name: "clock"` בסימון שלו.

## המפל

ה-[`style`](../../reference/navkit/widget.md#widgetstyle) של ווידג'ט הוא ערך מחושב, בסדר הזה:

1. הסגנון של ההורה (כל שדה של `Style` עובר בירושה),
2. הכללים המתאימים,
3. ה-[`inline_style`](../../reference/navkit/widget.md#widgetinline_style) של הווידג'ט עצמו.

ווידג'ט שהגיליון אינו אומר עליו דבר נראה כמו המכיל שלו. אי אפשר להציב ערך ב-`style`; כדי לשנות את הסגנון של ווידג'ט בודד משתמשים בסגנון המוטבע שלו, או מתייגים אותו במחלקה:

```python
widget.merge_style("bg: red")        # overlays one property, keeps the rest
widget.inline_style = "fg: white; bold: true"  # replaces the inline style
widget.add_class("warning")          # matches .warning rules
widget.remove_class("warning")
```

רק תכונות ריאקטיביות משנות סגנון: `:state` שקורא תכונה רגילה מתאים פעם אחת ולעולם לא שוב.

## חלקים

מה שווידג'ט מצייר ואינו ווידג'ט בפני עצמו -- השורות של רשימה, הכותרת של מסגרת -- הוא חלק. הווידג'ט מצהיר על החלקים שלו ומעביר את המצבים שלהם כשהוא מצייר.

<!-- test -->
```python
from navkit.application import Application
from navkit.reactive import reactive
from navkit.style import BLUE, CYAN, WHITE, YELLOW
from navkit.stylesheet import parse
from navkit.widget import Widget


class Names(Widget):
    parts = ("row",)
    items: tuple[str, ...] = reactive(())
    cursor: int = reactive(0)

    def render(self, surface):
        surface.fill(0, 0, self.width, self.height, " ", self.style)
        for y, name in enumerate(self.items[: self.height]):
            style = self.part_style("row", selected=y == self.cursor, classes=[name.rsplit(".", 1)[-1]])
            surface.draw_text(0, y, name.ljust(self.width), style, self.width)


sheet = parse("""
Names { fg: white; bg: blue }
Names::row.py { fg: yellow }
Names::row:selected { bg: cyan }
""")
names = Names(width=20, height=5)
Application(names, stylesheet=sheet)  # attaching it to an application gives it the sheet
names.items = ("setup.py", "README.md")

assert names.style.fg == WHITE and names.style.bg == BLUE
assert names.part_style("row", selected=True, classes=["py"]).bg == CYAN
assert names.part_style("row", classes=["py"]).fg == YELLOW
```

- `part_style(part, *, classes=(), **states)` מקבלת את המחלקות והמצבים של החלק; רק מצבים אמיתיים נספרים.
- חלק יורש מהסגנון של הווידג'ט עצמו; מצב או מחלקה של הווידג'ט עצמו יכולים לצמצם חלק: `Panel:active::row`, `EditWindow.modified::title`.
- שם חלק שהווידג'ט אינו מונה ב-`parts` זורק חריגה בציור הראשון.
- פתרו חלק פעם אחת לכל שורה או לכל פריים, לא לכל תא.

## מאפייני סגנון

הגדרה שאינה צבע -- מסגרת, סדרת תווים -- היא [`StyleProperty`](../../reference/navkit/stylesheet.md#styleproperty) שמוצהר על הווידג'ט שקורא אותה. ברירת המחדל קובעת את הטיפוס; `values` מגביל מילת מפתח לאוצר מילים. אלה אינם עוברים בירושה.

<!-- test -->
```python
from navkit.application import Application
from navkit.stylesheet import StyleProperty, parse
from navkit.widget import Widget


class Meter(Widget):
    meter_marks = StyleProperty("blocks", values=("blocks", "hashes"))

    def render(self, surface):
        mark = "#" if self.meter_marks == "hashes" else "█"
        surface.draw_text(0, 0, mark * 5, self.style)


meter = Meter(name="cpu")
Application(meter, stylesheet=parse("#cpu { meter_marks: hashes }"))
assert meter.meter_marks == "hashes"

other = Meter()
other.merge_style("meter_marks: blocks")
assert other.meter_marks == "blocks"
```

קריאת מאפיין סגנון נותנת את התשובה של המפל; הצבה בו זורקת חריגה. גיליון שמציין מאפיין שאף ווידג'ט מיובא אינו מצהיר עליו נדחה, ולכן **גיליון מפוענח אחרי שהווידג'טים שהוא מעצב יובאו**. `Widget.border` (`single`, `double`, ...) ו-`Widget.caret` (צורת הסמן) מוצהרים על כל ווידג'ט.

## בסימון

בלוק `style:` של רכיב הוא הסגנון המוטבע שלו, בדקדוק הערכים של הגיליון עצמו, כולל משתנים:

```nml
from navkit.widget import Widget

StatusLine(Widget):
    name: "status"
    style:
        fg: black
        bg: $accent
```

## טעינת גיליונות וערכות נושא

[`parse(text)`](../../reference/navkit/stylesheet.md#parse) קוראת גיליון אחד; [`read(*paths)`](../../reference/navkit/stylesheet.md#read) ו-[`load(pairs)`](../../reference/navkit/stylesheet.md#load) ממזגות כמה גיליונות לפי הסדר. המשתנים מכולם ממוזגים קודם, והמאוחרים גוברים, כך שערכת נושא היא גיליון של הגדרות משתנים שנטען אחרי הכללים.

```python
from navkit.stylesheet import read

app.stylesheet = read("app.nss", "themes/dark.nss")  # reactive: the next frame repaints in the new colours
```

ווידג'ט יכול להביא גיליון משלו ב-[`stylesheet`](../../reference/navkit/widget.md#widgetstylesheet), שאז שולט בו ובתת-העץ שלו במקום הגיליון של היישום.

הכללים של Navigator נמצאים ב-`navigator/styles/navigator.nss` (יחד עם `attributes.nss`); כל ערכת נושא ב-`navigator/styles/themes/` מגדירה את המשתנים. `load_scheme(theme)` ב-`navigator/lib/appearance/scheme.py` מייבאת את הווידג'טים וקוראת אותם לפי הסדר:

```python
from navigator.lib.appearance.scheme import load_scheme

app.stylesheet = load_scheme("nord")
```

`--theme NAME` בוחר אחת בהפעלה ו-`--list-themes` מונה אותן; הפלטות של המשתמש מ*אפשרויות > צבעים* וערכות הנושא השמורות נמצאות לצד `navigator.ini`.
