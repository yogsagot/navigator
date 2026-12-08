<!-- source: 315cf2589486 -->
# Ҷадвалҳои услубҳо

Рангҳо ҳеҷ гоҳ дар код навишта намешаванд. Виҷет бо `self.style` ё `self.part_style(...)` мекашад ва ҷадвали
услубҳои `.nss` мегӯяд, ки онҳо чӣ ҳастанд. Забон аз рӯи шакл CSS аст: селекторҳо, қавсҳои фигурӣ, каскад аз рӯи
дараҷаи мушаххасӣ.

## Ҷадвал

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

Эълонҳо майдонҳои [`Style`](../../reference/navkit/style.md#style) мебошанд -- `fg`, `bg`, `bold`, `dim`, `italic`,
`underline`, `reverse`, `strike` -- ё хосияте, ки виҷет эълон мекунад (дар поён). Қиматҳо литералҳоянд:

| Навъ | Навиштан |
|---|---|
| ранги номдор | `black` ... `light_gray`, `dark_gray` ... `white` (шонздаҳ номи VGA) |
| индекси палитра | аз `0` то `255` |
| ранги ҳақиқӣ (true colour) | `#0088ff`, `rgb(0, 136, 255)` |
| ранги худи терминал | `default` (дар `fg` ва `bg`) |
| байрақ | `true`, `false` |
| тағйирёбанда | `$name` |

Хосияти номаълум, қимати хонданашаванда ё тағйирёбандаи муайяннашуда хатоест, ки сатрро ном мебарад.

## Селекторҳо

| Селектор | Ба чӣ мувофиқ аст |
|---|---|
| `Panel` | виҷете, ки синфаш ё синфи асосиаш `Panel` ном дорад |
| `.default` | виҷете, ки ин синф дар `classes`-и он ҳаст |
| `:focused` | виҷете, ки атрибути ҳамноми он рост аст (`focused`, `focus_within`, `hovered`, `inert` ё ҳар атрибути реактивии худатон) |
| `:not(.hidden)` | инкори селектори мураккаб |
| `#clock` | виҷете, ки `name`-аш `clock` аст |
| `Panel::row` | *қисме*, ки виҷет мекашад, на виҷет |
| `Dialog Button`, `Dialog > Button` | наслӣ, фарзанд |

Дараҷаи мушаххасӣ мисли CSS аст: номҳо, баъд синфҳо ва ҳолатҳо, баъд навъҳо. Ҳангоми баробарӣ қоидае ғолиб меояд, ки
дертар бор шудааст. `!important` вуҷуд надорад.

`#name` ба [`Widget.name`](../../reference/navkit/widget.md#widgetname)-и реактивӣ мувофиқ меояд, на ба `id`-и
нишонагузорӣ. Виҷете, ки қоида онро ном мебарад, дар нишонагузориаш `name: "clock"` лозим дорад.

## Каскад

[`style`](../../reference/navkit/widget.md#widgetstyle)-и виҷет бо ин тартиб ҳисоб карда мешавад:

1. услуби волид (ҳар майдони `Style` мерос гирифта мешавад),
2. қоидаҳои мувофиқ,
3. [`inline_style`](../../reference/navkit/widget.md#widgetinline_style)-и худи виҷет.

Виҷете, ки ҷадвал дар бораи он чизе намегӯяд, ба контейнераш монанд аст. `style`-ро таъин кардан мумкин нест; як
виҷетро бо услуби дохилхаттии он ё бо додани синф ба он аз нав услуб диҳед:

```python
widget.merge_style("bg: red")        # overlays one property, keeps the rest
widget.inline_style = "fg: white; bold: true"  # replaces the inline style
widget.add_class("warning")          # matches .warning rules
widget.remove_class("warning")
```

Танҳо атрибутҳои реактивӣ услубро аз нав муайян мекунанд: `:state`, ки атрибути оддиро мехонад, як бор мувофиқ меояд
ва дигар ҳеҷ гоҳ.

## Қисмҳо

Он чизе, ки виҷет мекашад, вале виҷети алоҳида нест -- сатрҳои рӯйхат, сарлавҳаи чаҳорчӯба -- қисм аст. Виҷет қисмҳои
худро эълон мекунад ва ҳангоми кашидан ҳолатҳои онҳоро медиҳад.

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

- `part_style(part, *, classes=(), **states)` синфҳо ва ҳолатҳои қисмро мегирад; танҳо ҳолатҳои ростқимат ба ҳисоб
  мераванд.
- Қисм аз услуби худи виҷет мерос мегирад; ҳолат ё синфи худи виҷет метавонад қисмро маҳдуд кунад:
  `Panel:active::row`, `EditWindow.modified::title`.
- Номи қисме, ки виҷет дар `parts` номбар намекунад, ҳангоми аввалин кашидан истисно мебарорад.
- Қисмро як бор дар як сатр ё кадр ҳал кунед, на дар ҳар катак.

## Хосиятҳои услуб

Танзиме, ки ранг нест -- ҳошия, маҷмӯи аломатҳо -- [`StyleProperty`](../../reference/navkit/stylesheet.md#styleproperty)
аст, ки дар виҷете, ки онро мехонад, эълон шудааст. Қимати пешфарз навъро муайян мекунад; `values` калимаи калидиро бо
луғат маҳдуд мекунад. Инҳо мерос гирифта намешаванд.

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

Хондани хосияти услуб ҷавоби каскадро медиҳад; таъин кардани он истисно мебарорад. Ҷадвале, ки хосиятеро ном мебарад,
ки ҳеҷ виҷети воридшуда эълон накардааст, рад карда мешавад, бинобар ин **ҷадвал пас аз ворид шудани виҷетҳое, ки он
услуб медиҳад, таҳлил карда мешавад**. `Widget.border` (`single`, `double`, ...) ва `Widget.caret` (шакли курсор) дар
ҳар виҷет эълон шудаанд.

## Дар нишонагузорӣ

Блоки `style:`-и компонент услуби дохилхаттии он аст, бо грамматикаи қиматҳои худи ҷадвал, тағйирёбандаҳо низ:

```nml
from navkit.widget import Widget

StatusLine(Widget):
    name: "status"
    style:
        fg: black
        bg: $accent
```

## Бор кардани ҷадвалҳо ва мавзӯъҳо

[`parse(text)`](../../reference/navkit/stylesheet.md#parse) як ҷадвалро мехонад;
[`read(*paths)`](../../reference/navkit/stylesheet.md#read) ва [`load(pairs)`](../../reference/navkit/stylesheet.md#load)
якчандтоашро бо тартиб якҷоя мекунанд. Аввал тағйирёбандаҳои ҳамаашон якҷоя мешаванд, охирон ғолиб меоянд, бинобар ин
мавзӯъ ҷадвали таърифҳои тағйирёбандаҳост, ки пас аз қоидаҳо бор карда мешавад.

```python
from navkit.stylesheet import read

app.stylesheet = read("app.nss", "themes/dark.nss")  # reactive: the next frame repaints in the new colours
```

Виҷет метавонад ҷадвали худро дар [`stylesheet`](../../reference/navkit/widget.md#widgetstylesheet) биёрад, ки он гоҳ
ба ҷои ҷадвали барнома худи он ва зердарахти онро идора мекунад.

Қоидаҳои Navigator `navigator/styles/navigator.nss` мебошанд (бо `attributes.nss`); ҳар мавзӯъ дар
`navigator/styles/themes/` тағйирёбандаҳоро муайян мекунад. `load_scheme(theme)` дар
`navigator/lib/appearance/scheme.py` виҷетҳоро ворид мекунад ва онҳоро бо тартиб мехонад:

```python
from navigator.lib.appearance.scheme import load_scheme

app.stylesheet = load_scheme("nord")
```

`--theme NAME` ҳангоми оғоз якеашро интихоб мекунад ва `--list-themes` онҳоро номбар мекунад; палитраҳои корбар дар
*Параметрҳо > Рангҳо* ва мавзӯъҳои захирашуда дар паҳлӯи `navigator.ini` нигоҳ дошта мешаванд.
