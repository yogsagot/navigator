<!-- source: 315cf2589486 -->
# أوراق الأنماط

لا تُكتب الألوان في الشيفرة أبدًا. يرسم الويدجت بـ `self.style` أو `self.part_style(...)`، وورقة أنماط `.nss` هي التي تحدد ما هما. اللغة على هيئة CSS: محدِّدات، وأقواس معقوصة، وتتالٍ (cascade) بحسب الخصوصية.

## ورقة أنماط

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

التصريحات هي حقول [`Style`](../../reference/navkit/style.md#style) -- `fg` و`bg` و`bold` و`dim` و`italic` و`underline` و`reverse` و`strike` -- أو خاصية يصرّح عنها ويدجت (انظر أدناه). القيم حرفية:

| النوع | الكتابة |
|---|---|
| لون مسمّى | `black` ... `light_gray`، `dark_gray` ... `white` (أسماء VGA الستة عشر) |
| رقم في لوحة الألوان | من `0` إلى `255` |
| لون حقيقي (true colour) | `#0088ff`، `rgb(0, 136, 255)` |
| لون الطرفية نفسها | `default` (على `fg` و`bg`) |
| راية | `true`، `false` |
| متغير | `$name` |

الخاصية غير المعروفة، أو القيمة التي لا تُقرأ، أو المتغير غير المعرَّف خطأٌ يذكر رقم السطر.

## المحدِّدات

| المحدِّد | يطابق |
|---|---|
| `Panel` | ويدجت اسم صنفه، أو اسم أحد أصنافه الأساسية، هو `Panel` |
| `.default` | ويدجت يحمل ذلك الصنف في `classes` |
| `:focused` | ويدجت سمته (attribute) التي بهذا الاسم صحيحة (`focused`، `focus_within`، `hovered`، `inert`، أو أي سمة تفاعلية من سماتك) |
| `:not(.hidden)` | نفي محدِّد مركّب |
| `#clock` | ويدجت قيمة `name` فيه هي `clock` |
| `Panel::row` | *جزء* يرسمه الويدجت، لا ويدجت |
| `Dialog Button`، `Dialog > Button` | سليل، ابن مباشر |

الخصوصية هي خصوصية CSS: الأسماء، ثم الأصناف والحالات، ثم الأنواع. وعند التعادل تغلب القاعدة المحمَّلة لاحقًا. لا يوجد `!important`.

يطابق `#name` الخاصية التفاعلية [`Widget.name`](../../reference/navkit/widget.md#widgetname)، لا `id` في الترميز. الويدجت الذي تسمّيه قاعدة يحتاج إلى `name: "clock"` في ترميزه.

## التتالي

يُحسب [`style`](../../reference/navkit/widget.md#widgetstyle) الخاص بالويدجت بهذا الترتيب:

1. نمط الأب (كل حقول `Style` تُورَث)،
2. القواعد المطابقة،
3. [`inline_style`](../../reference/navkit/widget.md#widgetinline_style) الخاص بالويدجت نفسه.

الويدجت الذي لا تقول عنه الورقة شيئًا يبدو مثل حاويته. لا يمكن إسناد قيمة إلى `style`؛ أعد تنسيق ويدجت واحد عبر نمطه المضمَّن، أو بوسمه بصنف:

```python
widget.merge_style("bg: red")        # overlays one property, keeps the rest
widget.inline_style = "fg: white; bold: true"  # replaces the inline style
widget.add_class("warning")          # matches .warning rules
widget.remove_class("warning")
```

السمات التفاعلية وحدها تعيد التنسيق: `:state` الذي يقرأ سمة عادية يطابق مرة واحدة ثم لا يعود أبدًا.

## الأجزاء

ما يرسمه الويدجت وليس ويدجتًا قائمًا بذاته -- صفوف القائمة، عنوان الإطار -- هو جزء. يصرّح الويدجت عن أجزائه ويمرّر حالاتها حين يرسم.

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

- يأخذ `part_style(part, *, classes=(), **states)` أصناف الجزء وحالاته؛ ولا تُحتسب إلا الحالات الصحيحة.
- يرث الجزء من نمط الويدجت نفسه؛ ويمكن لحالة الويدجت نفسه أو لصنفه أن يضيّق الجزء: `Panel:active::row`، `EditWindow.modified::title`.
- اسم الجزء الذي لا يدرجه الويدجت في `parts` يرفع استثناء عند أول رسم.
- احسب الجزء مرة لكل صف أو إطار، لا لكل خلية.

## خصائص النمط

الإعداد الذي ليس لونًا -- إطار، مجموعة من المحارف -- هو [`StyleProperty`](../../reference/navkit/stylesheet.md#styleproperty) يُصرَّح عنه على الويدجت الذي يقرؤه. القيمة الافتراضية تحدد النوع؛ و`values` تحصر الكلمة المفتاحية في مفردات معينة. هذه لا تُورَث.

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

قراءة خاصية نمط تعطي جواب التتالي؛ وإسناد قيمة إليها يرفع استثناء. الورقة التي تسمّي خاصية لا يصرّح عنها أي ويدجت مستورد تُرفض، لذا **تُحلَّل الورقة بعد استيراد الويدجتات التي تنسّقها**. `Widget.border` (`single`، `double`، ...) و`Widget.caret` (شكل المؤشر) مصرَّح عنهما على كل ويدجت.

## في الترميز

كتلة `style:` في المكوّن هي نمطه المضمَّن، بقواعد قيم الورقة نفسها، والمتغيرات ضمنها:

```nml
from navkit.widget import Widget

StatusLine(Widget):
    name: "status"
    style:
        fg: black
        bg: $accent
```

## تحميل الأوراق والسمات

يقرأ [`parse(text)`](../../reference/navkit/stylesheet.md#parse) ورقة واحدة؛ ويدمج [`read(*paths)`](../../reference/navkit/stylesheet.md#read) و[`load(pairs)`](../../reference/navkit/stylesheet.md#load) عدة أوراق بالترتيب. تُدمج المتغيرات من جميعها أولًا، والأحدث يغلب، لذا فالسمة (theme) ورقة من تعريفات المتغيرات تُحمَّل بعد القواعد.

```python
from navkit.stylesheet import read

app.stylesheet = read("app.nss", "themes/dark.nss")  # reactive: the next frame repaints in the new colours
```

يمكن للويدجت أن يحمل ورقته الخاصة في [`stylesheet`](../../reference/navkit/widget.md#widgetstylesheet)، فتحكمه هو وشجرته الفرعية بدل ورقة التطبيق.

قواعد Navigator في `navigator/styles/navigator.nss` (مع `attributes.nss`)؛ وكل سمة في `navigator/styles/themes/` تعرّف المتغيرات. تستورد `load_scheme(theme)` في `navigator/lib/appearance/scheme.py` الويدجتات وتقرأ الأوراق بالترتيب:

```python
from navigator.lib.appearance.scheme import load_scheme

app.stylesheet = load_scheme("nord")
```

يختار `--theme NAME` سمة عند البدء ويذكر `--list-themes` أسماءها؛ ولوحات ألوان المستخدم من خيارات > الألوان وسماته المحفوظة توجد بجانب `navigator.ini`.
