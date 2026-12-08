<!-- source: 315cf2589486 -->
# Загварын хүснэгт

Өнгийг кодонд хэзээ ч бичдэггүй. Виджет `self.style` эсвэл `self.part_style(...)`-ээр зурдаг бөгөөд тэдгээр нь юу болохыг `.nss` загварын хүснэгт (stylesheet) хэлнэ. Хэл нь хэлбэрээрээ CSS: сонгогч (selector), их хаалт, тодорхой байдлаар (specificity) тогтох каскад.

## Хүснэгт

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

Зарлалууд нь [`Style`](../../reference/navkit/style.md#style)-ийн талбарууд -- `fg`, `bg`, `bold`, `dim`, `italic`, `underline`, `reverse`, `strike` -- эсвэл виджетийн зарласан шинж чанар (доор үзнэ үү). Утгууд нь шууд утгууд:

| Төрөл | Бичих хэлбэр |
|---|---|
| нэртэй өнгө | `black` ... `light_gray`, `dark_gray` ... `white` (VGA-ийн арван зургаан нэр) |
| палитрын индекс | `0`-ээс `255` хүртэл |
| бодит өнгө (true colour) | `#0088ff`, `rgb(0, 136, 255)` |
| терминалын өөрийнх | `default` (`fg` болон `bg` дээр) |
| туг | `true`, `false` |
| хувьсагч | `$name` |

Үл мэдэгдэх шинж чанар, уншиж болохгүй утга эсвэл тодорхойлогдоогүй хувьсагч нь мөрийг нэрлэсэн алдаа болно.

## Сонгогч

| Сонгогч | Таарах зүйл |
|---|---|
| `Panel` | класс нь эсвэл үндсэн класс нь `Panel` нэртэй виджет |
| `.default` | `classes`-дээ тэр класстай виджет |
| `:focused` | тэр нэртэй атрибут нь үнэн байгаа виджет (`focused`, `focus_within`, `hovered`, `inert`, эсвэл таны аливаа реактив атрибут) |
| `:not(.hidden)` | нийлмэл сонгогчийн үгүйсгэл |
| `#clock` | `name` нь `clock` байгаа виджет |
| `Panel::row` | виджет биш, виджетийн зурдаг *хэсэг* |
| `Dialog Button`, `Dialog > Button` | үр удам, хүүхэд |

Тодорхой байдал нь CSS-ийнхтэй ижил: нэр, дараа нь класс ба төлөв, дараа нь төрөл. Тэнцвэл сүүлд ачаалсан дүрэм давамгайлна. `!important` байхгүй.

`#name` нь тэмдэглэгээний `id`-тай биш, реактив [`Widget.name`](../../reference/navkit/widget.md#widgetname)-тэй таарна. Дүрэмд нэрлэгдсэн виджетэд тэмдэглэгээнд нь `name: "clock"` хэрэгтэй.

## Каскад

Виджетийн [`style`](../../reference/navkit/widget.md#widgetstyle) нь тооцоолсон утга бөгөөд дараах дарааллаар тогтоно:

1. эцэг виджетийн загвар (`Style`-ийн талбар бүр өвлөгдөнө),
2. таарсан дүрмүүд,
3. виджетийн өөрийн [`inline_style`](../../reference/navkit/widget.md#widgetinline_style).

Хүснэгтэд огт дурдагдаагүй виджет нь агуулагчтайгаа адилхан харагдана. `style`-д утга оноож болохгүй; ганц виджетийн загварыг түүний шугаман загвараар (inline style) эсвэл класс өгөх замаар өөрчилнө үү:

```python
widget.merge_style("bg: red")        # overlays one property, keeps the rest
widget.inline_style = "fg: white; bold: true"  # replaces the inline style
widget.add_class("warning")          # matches .warning rules
widget.remove_class("warning")
```

Зөвхөн реактив атрибутууд загварыг шинэчилнэ: энгийн атрибут уншдаг `:state` нэг удаа таараад дахин хэзээ ч таарахгүй.

## Хэсэг

Виджетийн зурдаг боловч өөрөө виджет биш зүйл -- жагсаалтын мөрүүд, хүрээний гарчиг -- нь хэсэг юм. Виджет хэсгүүдээ зарлаж, зурахдаа тэдгээрийн төлвийг дамжуулна.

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

- `part_style(part, *, classes=(), **states)` нь хэсгийн класс болон төлвүүдийг авна; зөвхөн үнэн төлвүүд тооцогдоно.
- Хэсэг виджетийн өөрийн загвараас өвлөнө; виджетийн өөрийн төлөв эсвэл класс хэсгийг нарийсгаж болно: `Panel:active::row`, `EditWindow.modified::title`.
- Виджетийн `parts`-д жагсаагдаагүй хэсгийн нэр анхны зурах үед онцгой тохиолдол (exception) үүсгэнэ.
- Хэсгийг нүд бүрт биш, мөр эсвэл кадр бүрт нэг удаа тодорхойлно уу.

## Загварын шинж чанар

Өнгө биш тохиргоо -- хүрээ, тэмдэгтүүдийн багц -- нь түүнийг уншдаг виджет дээр зарласан [`StyleProperty`](../../reference/navkit/stylesheet.md#styleproperty) юм. Анхдагч утга нь төрлийг өгнө; `values` нь түлхүүр үгийг тодорхой үгсийн санд хязгаарлана. Эдгээр нь өвлөгдөхгүй.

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

Загварын шинж чанарыг унших нь каскадын хариуг өгнө; түүнд утга оноох нь онцгой тохиолдол үүсгэнэ. Импортлогдсон ямар ч виджет зарлаагүй шинж чанарыг нэрлэсэн хүснэгтээс татгалздаг тул **хүснэгтийг түүний загварчлах виджетүүдийг импортолсны дараа задлан шинжилнэ**. `Widget.border` (`single`, `double`, ...) болон `Widget.caret` (курсорын хэлбэр) нь виджет бүр дээр зарлагдсан байдаг.

## Тэмдэглэгээнд

Компонентын `style:` блок нь түүний шугаман загвар бөгөөд хүснэгтийн өөрийн утгын дүрмээр, хувьсагчтайгаа бичигдэнэ:

```nml
from navkit.widget import Widget

StatusLine(Widget):
    name: "status"
    style:
        fg: black
        bg: $accent
```

## Хүснэгт ба сэдвийг ачаалах

[`parse(text)`](../../reference/navkit/stylesheet.md#parse) нь нэг хүснэгт уншина; [`read(*paths)`](../../reference/navkit/stylesheet.md#read) болон [`load(pairs)`](../../reference/navkit/stylesheet.md#load) нь хэд хэдийг дарааллаар нь нэгтгэнэ. Бүгдийнх нь хувьсагчдыг эхлээд нэгтгэх бөгөөд сүүлийнх нь давамгайлдаг тул сэдэв нь дүрмүүдийн дараа ачаалагддаг хувьсагчийн тодорхойлолтуудын хүснэгт юм.

```python
from navkit.stylesheet import read

app.stylesheet = read("app.nss", "themes/dark.nss")  # reactive: the next frame repaints in the new colours
```

Виджет [`stylesheet`](../../reference/navkit/widget.md#widgetstylesheet)-д өөрийн хүснэгтийг авчирч болох бөгөөд тэр нь програмын хүснэгтийн оронд түүнийг болон түүний дэд модыг удирдана.

Navigator-ийн дүрмүүд нь `navigator/styles/navigator.nss` (`attributes.nss`-тэй хамт); `navigator/styles/themes/` дахь сэдэв бүр хувьсагчдыг тодорхойлно. `navigator/lib/appearance/scheme.py` дахь `load_scheme(theme)` нь виджетүүдийг импортлоод тэднийг дарааллаар нь уншина:

```python
from navigator.lib.appearance.scheme import load_scheme

app.stylesheet = load_scheme("nord")
```

`--theme NAME` нь эхлэхэд аль нэгийг сонгож, `--list-themes` нь тэдгээрийг нэрлэнэ; хэрэглэгчийн *Сонголтууд > Өнгө* цэсээр тохируулсан палитрууд болон хадгалсан сэдвүүд `navigator.ini`-ийн хажууд байрлана.
