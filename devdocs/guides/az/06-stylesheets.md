<!-- source: 315cf2589486 -->
# Üslub cədvəlləri

Rənglər heç vaxt kodda yazılmır. Vidcet `self.style` və ya `self.part_style(...)` ilə çəkir, bunların nə olduğunu isə `.nss` üslub cədvəli (stylesheet) deyir. Dil forma baxımından CSS-dir: selektorlar, fiqurlu mötərizələr, spesifikliyə görə kaskad.

## Cədvəl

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

Bəyannamələr [`Style`](../../reference/navkit/style.md#style) sinfinin sahələridir -- `fg`, `bg`, `bold`, `dim`, `italic`, `underline`, `reverse`, `strike` -- və ya vidcetin elan etdiyi xassədir (aşağıda). Qiymətlər literallardır:

| Növ | Yazılışı |
|---|---|
| adlı rəng | `black` ... `light_gray`, `dark_gray` ... `white` (on altı VGA adı) |
| palitra indeksi | `0`-dan `255`-ə qədər |
| həqiqi rəng (true colour) | `#0088ff`, `rgb(0, 136, 255)` |
| terminalın öz rəngi | `default` (`fg` və `bg` üçün) |
| bayraq | `true`, `false` |
| dəyişən | `$name` |

Naməlum xassə, oxuna bilməyən qiymət və ya təyin olunmamış dəyişən sətri göstərən xətadır.

## Selektorlar

| Selektor | Nəyə uyğun gəlir |
|---|---|
| `Panel` | sinfinin və ya baza sinfinin adı `Panel` olan vidcet |
| `.default` | `classes` siyahısında həmin sinif olan vidcet |
| `:focused` | həmin adlı atributu doğru olan vidcet (`focused`, `focus_within`, `hovered`, `inert` və ya sizin istənilən reaktiv atributunuz) |
| `:not(.hidden)` | mürəkkəb selektorun inkarı |
| `#clock` | `name` xassəsi `clock` olan vidcet |
| `Panel::row` | vidcetin çəkdiyi *hissə*, vidcet deyil |
| `Dialog Button`, `Dialog > Button` | nəsil, birbaşa uşaq |

Spesifiklik CSS-dəki kimidir: əvvəlcə adlar, sonra siniflər və vəziyyətlər, sonra tiplər. Bərabərlikdə sonra yüklənmiş qayda qalib gəlir. `!important` yoxdur.

`#name` nişanlamadakı `id`-yə deyil, reaktiv [`Widget.name`](../../reference/navkit/widget.md#widgetname) xassəsinə uyğun gəlir. Qaydanın adını çəkdiyi vidcetin nişanlamasında `name: "clock"` olmalıdır.

## Kaskad

Vidcetin [`style`](../../reference/navkit/widget.md#widgetstyle) xassəsi hesablanan qiymətdir və bu ardıcıllıqla qurulur:

1. valideynin üslubu (hər `Style` sahəsi irsən keçir),
2. uyğun gələn qaydalar,
3. vidcetin öz [`inline_style`](../../reference/navkit/widget.md#widgetinline_style) xassəsi.

Cədvəlin heç nə demədiyi vidcet öz konteyneri kimi görünür. `style` xassəsinə qiymət mənimsədilə bilməz; tək bir vidcetin üslubunu onun daxili üslubu (inline style) ilə və ya ona sinif əlavə etməklə dəyişin:

```python
widget.merge_style("bg: red")        # overlays one property, keeps the rest
widget.inline_style = "fg: white; bold: true"  # replaces the inline style
widget.add_class("warning")          # matches .warning rules
widget.remove_class("warning")
```

Üslubu yalnız reaktiv atributlar dəyişir: adi atributu oxuyan `:state` bir dəfə uyğun gəlir və bir daha heç vaxt.

## Hissələr

Vidcetin çəkdiyi, lakin özü ayrıca vidcet olmayan şey -- siyahının sətirləri, çərçivənin başlığı -- hissədir. Vidcet öz hissələrini elan edir və çəkərkən onların vəziyyətlərini ötürür.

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

- `part_style(part, *, classes=(), **states)` hissənin siniflərini və vəziyyətlərini qəbul edir; yalnız doğru (truthy) vəziyyətlər nəzərə alınır.
- Hissə vidcetin öz üslubundan irsən alır; vidcetin öz vəziyyəti və ya sinfi hissəni daralda bilər: `Panel:active::row`, `EditWindow.modified::title`.
- Vidcetin `parts` siyahısında olmayan hissə adı ilk çəkilişdə istisna atır.
- Hissəni hər xana üçün deyil, hər sətir və ya kadr üçün bir dəfə həll edin.

## Üslub xassələri

Rəng olmayan parametr -- çərçivə, simvollar dəsti -- onu oxuyan vidcetdə elan edilmiş [`StyleProperty`](../../reference/navkit/stylesheet.md#styleproperty)-dir. Standart qiymət tipi müəyyən edir; `values` açar sözü müəyyən lüğətlə məhdudlaşdırır. Bunlar irsən keçmir.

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

Üslub xassəsini oxumaq kaskadın cavabını verir; ona qiymət mənimsətmək istisna atır. Heç bir idxal olunmuş vidcetin elan etmədiyi xassənin adını çəkən cədvəl rədd edilir, buna görə **cədvəl üslublandırdığı vidcetlər idxal edildikdən sonra təhlil olunur**. `Widget.border` (`single`, `double`, ...) və `Widget.caret` (kursorun forması) hər vidcetdə elan edilib.

## Nişanlamada

Komponentin `style:` bloku onun daxili üslubudur, cədvəlin öz qiymət qrammatikası ilə, dəyişənlər də daxil olmaqla:

```nml
from navkit.widget import Widget

StatusLine(Widget):
    name: "status"
    style:
        fg: black
        bg: $accent
```

## Cədvəllərin və mövzuların yüklənməsi

[`parse(text)`](../../reference/navkit/stylesheet.md#parse) bir cədvəli oxuyur; [`read(*paths)`](../../reference/navkit/stylesheet.md#read) və [`load(pairs)`](../../reference/navkit/stylesheet.md#load) bir neçəsini ardıcıllıqla birləşdirir. Əvvəlcə hamısının dəyişənləri birləşdirilir və sonrakılar qalib gəlir, buna görə mövzu qaydalardan sonra yüklənən dəyişən tərifləri cədvəlidir.

```python
from navkit.stylesheet import read

app.stylesheet = read("app.nss", "themes/dark.nss")  # reactive: the next frame repaints in the new colours
```

Vidcet öz cədvəlini [`stylesheet`](../../reference/navkit/widget.md#widgetstylesheet) xassəsində gətirə bilər; o zaman tətbiqin cədvəli əvəzinə bu cədvəl həmin vidcetə və onun alt ağacına hakim olur.

Navigator-un qaydaları `navigator/styles/navigator.nss` faylındadır (`attributes.nss` ilə birlikdə); `navigator/styles/themes/` qovluğundakı hər mövzu dəyişənləri təyin edir. `navigator/lib/appearance/scheme.py` faylındakı `load_scheme(theme)` vidcetləri idxal edir və onları ardıcıllıqla oxuyur:

```python
from navigator.lib.appearance.scheme import load_scheme

app.stylesheet = load_scheme("nord")
```

`--theme NAME` başlanğıcda birini seçir, `--list-themes` isə onların adlarını sadalayır; istifadəçinin *Seçimlər > Rənglər* palitraları və saxlanmış mövzuları `navigator.ini` faylının yanında yerləşir.
