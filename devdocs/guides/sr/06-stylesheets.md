<!-- source: 315cf2589486 -->
# Табеле стилова

Боје се никада не пишу у коду. Виџет исцртава помоћу `self.style` или `self.part_style(...)`, а табела стилова
(stylesheet) `.nss` каже шта је то. Језик по облику подсећа на CSS: селектори, витичасте заграде, каскада по
специфичности.

## Табела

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

Декларације су поља класе [`Style`](../../reference/navkit/style.md#style) -- `fg`, `bg`, `bold`, `dim`, `italic`,
`underline`, `reverse`, `strike` -- или својство које виџет декларише (видите ниже). Вредности су литерали:

| Врста | Запис |
|---|---|
| именована боја | `black` ... `light_gray`, `dark_gray` ... `white` (шеснаест VGA имена) |
| индекс палете | од `0` до `255` |
| права боја (true colour) | `#0088ff`, `rgb(0, 136, 255)` |
| сопствена боја терминала | `default` (за `fg` и `bg`) |
| заставица | `true`, `false` |
| променљива | `$name` |

Непознато својство, нечитљива вредност или недефинисана променљива је грешка која наводи ред.

## Селектори

| Селектор | Одговара |
|---|---|
| `Panel` | виџету чија се класа, или нека основна класа, зове `Panel` |
| `.default` | виџету који има ту класу у `classes` |
| `:focused` | виџету чији је атрибут тог имена тачан (`focused`, `focus_within`, `hovered`, `inert` или било који ваш реактивни атрибут) |
| `:not(.hidden)` | негацији сложеног селектора |
| `#clock` | виџету чије је `name` једнако `clock` |
| `Panel::row` | *делу* који виџет исцртава, а не виџету |
| `Dialog Button`, `Dialog > Button` | потомку, детету |

Специфичност је као у CSS-у: имена, затим класе и стања, затим типови. При истој специфичности побеђује правило
учитано касније. `!important` не постоји.

`#name` одговара реактивном [`Widget.name`](../../reference/navkit/widget.md#widgetname), а не `id`-у из означавања.
Виџету који правило именује потребно је `name: "clock"` у његовом означавању.

## Каскада

[`style`](../../reference/navkit/widget.md#widgetstyle) виџета је израчуната вредност (computed), овим редом:

1. стил родитеља (свако поље класе `Style` се наслеђује),
2. правила која одговарају,
3. сопствени [`inline_style`](../../reference/navkit/widget.md#widgetinline_style) виџета.

Виџет о коме табела не каже ништа изгледа као његов контејнер. `style` се не може доделити; један виџет се
престилизује преко његовог уграђеног стила или тако што му се дода класа:

```python
widget.merge_style("bg: red")        # overlays one property, keeps the rest
widget.inline_style = "fg: white; bold: true"  # replaces the inline style
widget.add_class("warning")          # matches .warning rules
widget.remove_class("warning")
```

Само реактивни атрибути мењају стил: `:state` који чита обичан атрибут одговара једном и никад више.

## Делови

Оно што виџет исцртава, а није засебан виџет -- редови листе, наслов оквира -- јесте део. Виџет декларише своје
делове и прослеђује њихова стања када исцртава.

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

- `part_style(part, *, classes=(), **states)` прима класе и стања дела; рачунају се само тачна стања.
- Део наслеђује сопствени стил виџета; сопствено стање или класа виџета може да сузи део:
  `Panel:active::row`, `EditWindow.modified::title`.
- Име дела које виџет не наводи у `parts` баца изузетак при првом исцртавању.
- Део разрешите једном по реду или кадру, а не по ћелији.

## Својства стила

Подешавање које није боја -- ивица, скуп знакова -- јесте
[`StyleProperty`](../../reference/navkit/stylesheet.md#styleproperty) декларисано на виџету који га чита.
Подразумевана вредност одређује тип; `values` ограничава кључну реч на речник. Она се не наслеђују.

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

Читање својства стила даје одговор каскаде; додела баца изузетак. Табела која именује својство које ниједан увезени
виџет не декларише бива одбијена, па се **табела парсира тек када су увезени виџети које стилизује**.
`Widget.border` (`single`, `double`, ...) и `Widget.caret` (облик курсора) декларисани су на сваком виџету.

## У означавању

Блок `style:` компоненте је њен уграђени стил, у граматици вредности саме табеле, укључујући променљиве:

```nml
from navkit.widget import Widget

StatusLine(Widget):
    name: "status"
    style:
        fg: black
        bg: $accent
```

## Учитавање табела и тема

[`parse(text)`](../../reference/navkit/stylesheet.md#parse) чита једну табелу;
[`read(*paths)`](../../reference/navkit/stylesheet.md#read) и [`load(pairs)`](../../reference/navkit/stylesheet.md#load)
спајају више њих редом. Прво се спајају променљиве из свих њих, при чему побеђују касније, тако да је тема табела
дефиниција променљивих учитана после правила.

```python
from navkit.stylesheet import read

app.stylesheet = read("app.nss", "themes/dark.nss")  # reactive: the next frame repaints in the new colours
```

Виџет може донети сопствену табелу у [`stylesheet`](../../reference/navkit/widget.md#widgetstylesheet), која тада
управља њиме и његовим подстаблом уместо табеле апликације.

Navigator-ова правила су у `navigator/styles/navigator.nss` (са `attributes.nss`); свака тема у
`navigator/styles/themes/` дефинише променљиве. `load_scheme(theme)` у `navigator/lib/appearance/scheme.py`
увози виџете и чита их редом:

```python
from navigator.lib.appearance.scheme import load_scheme

app.stylesheet = load_scheme("nord")
```

`--theme NAME` бира тему при покретању, а `--list-themes` их набраја; корисничке палете из *Опције > Боје* и
сачуване теме налазе се поред `navigator.ini`.
