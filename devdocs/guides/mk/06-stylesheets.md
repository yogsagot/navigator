<!-- source: 315cf2589486 -->
# Листови со стилови

Боите никогаш не се пишуваат во кодот. Виџетот исцртува со `self.style` или `self.part_style(...)`, а листот со
стилови `.nss` кажува што се тие. Јазикот по форма е CSS: селектори, загради, каскада според специфичноста.

## Лист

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

Декларациите се полињата на [`Style`](../../reference/navkit/style.md#style) -- `fg`, `bg`, `bold`, `dim`, `italic`,
`underline`, `reverse`, `strike` -- или својство што виџетот го декларира (подолу). Вредностите се литерали:

| Вид | Запис |
|---|---|
| именувана боја | `black` ... `light_gray`, `dark_gray` ... `white` (шеснаесетте VGA имиња) |
| индекс во палетата | `0` до `255` |
| вистинска боја (true colour) | `#0088ff`, `rgb(0, 136, 255)` |
| сопствената на терминалот | `default` (на `fg` и `bg`) |
| знаменце | `true`, `false` |
| променлива | `$name` |

Непознато својство, нечитлива вредност или недефинирана променлива е грешка што го именува редот.

## Селектори

| Селектор | Одговара на |
|---|---|
| `Panel` | виџет чија класа, или основна класа, се вика `Panel` |
| `.default` | виџет што ја има таа класа во `classes` |
| `:focused` | виџет чиј атрибут со тоа име е вистинит (`focused`, `focus_within`, `hovered`, `inert` или кој било ваш реактивен атрибут) |
| `:not(.hidden)` | негацијата на сложен селектор |
| `#clock` | виџет чие `name` е `clock` |
| `Panel::row` | *дел* што виџетот го исцртува, а не виџет |
| `Dialog Button`, `Dialog > Button` | потомок, дете |

Специфичноста е како во CSS: имиња, потоа класи и состојби, потоа типови. При нерешено победува правилото вчитано
подоцна. Нема `!important`.

`#name` одговара на реактивното [`Widget.name`](../../reference/navkit/widget.md#widgetname), не на `id` од јазикот за
означување. На виџет што го именува правило му треба `name: "clock"` во означувањето.

## Каскадата

[`style`](../../reference/navkit/widget.md#widgetstyle) на виџетот е пресметана вредност, по овој редослед:

1. стилот на родителот (секое поле на `Style` се наследува),
2. правилата што одговараат,
3. сопствениот [`inline_style`](../../reference/navkit/widget.md#widgetinline_style) на виџетот.

Виџет за кој листот не кажува ништо изгледа како неговиот контејнер. На `style` не може да му се доделува; стилот на
поединечен виџет се менува преку неговиот вграден стил или со додавање класа:

```python
widget.merge_style("bg: red")        # overlays one property, keeps the rest
widget.inline_style = "fg: white; bold: true"  # replaces the inline style
widget.add_class("warning")          # matches .warning rules
widget.remove_class("warning")
```

Стилот го менуваат само реактивните атрибути: `:state` што чита обичен атрибут одговара еднаш и никогаш повеќе.

## Делови

Она што виџетот го исцртува, а не е сопствен виџет -- редовите на листата, насловот на рамката -- е дел. Виџетот ги
декларира своите делови и ги предава нивните состојби кога исцртува.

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

- `part_style(part, *, classes=(), **states)` ги прима класите и состојбите на делот; се бројат само вистинитите
  состојби.
- Делот наследува од сопствениот стил на виџетот; сопствена состојба или класа на виџетот може да го стесни делот:
  `Panel:active::row`, `EditWindow.modified::title`.
- Име на дел што виџетот не го наведува во `parts` фрла исклучок при првото исцртување.
- Решавајте го делот еднаш по ред или кадар, а не по ќелија.

## Својства на стилот

Поставка што не е боја -- рамка, множество знаци -- е
[`StyleProperty`](../../reference/navkit/stylesheet.md#styleproperty) декларирано на виџетот што ја чита.
Стандардната вредност го дава типот; `values` го ограничува клучниот збор на речник. Тие не се наследуваат.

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

Читањето својство на стилот го дава одговорот на каскадата; доделувањето фрла исклучок. Лист што именува својство што
ниеден увезен виџет не го декларира се одбива, па **листот се парсира откако ќе се увезат виџетите што ги стилизира**.
`Widget.border` (`single`, `double`, ...) и `Widget.caret` (обликот на курсорот) се декларирани на секој виџет.

## Во јазикот за означување

Блокот `style:` на компонентата е нејзиниот вграден стил, во граматиката на вредности на самиот лист, вклучувајќи ги
и променливите:

```nml
from navkit.widget import Widget

StatusLine(Widget):
    name: "status"
    style:
        fg: black
        bg: $accent
```

## Вчитување листови и теми

[`parse(text)`](../../reference/navkit/stylesheet.md#parse) чита еден лист;
[`read(*paths)`](../../reference/navkit/stylesheet.md#read) и [`load(pairs)`](../../reference/navkit/stylesheet.md#load)
спојуваат неколку по ред. Најпрво се спојуваат променливите од сите нив, а подоцнежните победуваат, па темата е лист
со дефиниции на променливи вчитан по правилата.

```python
from navkit.stylesheet import read

app.stylesheet = read("app.nss", "themes/dark.nss")  # reactive: the next frame repaints in the new colours
```

Виџетот може да донесе свој лист во [`stylesheet`](../../reference/navkit/widget.md#widgetstylesheet), кој тогаш
управува со него и со неговото поддрво наместо листот на апликацијата.

Правилата на Navigator се `navigator/styles/navigator.nss` (со `attributes.nss`); секоја тема во
`navigator/styles/themes/` ги дефинира променливите. `load_scheme(theme)` во `navigator/lib/appearance/scheme.py`
ги увезува виџетите и ги чита по ред:

```python
from navigator.lib.appearance.scheme import load_scheme

app.stylesheet = load_scheme("nord")
```

`--theme NAME` избира една при стартот, а `--list-themes` ги именува; корисничките палети од *Опции > Бои* и
зачуваните теми се наоѓаат покрај `navigator.ini`.
