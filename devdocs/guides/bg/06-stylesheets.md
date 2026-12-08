<!-- source: 315cf2589486 -->
# Стилови листове

Цветовете никога не се пишат в кода. Уиджетът рисува със `self.style` или `self.part_style(...)`, а стиловият лист
`.nss` казва какво са те. Езикът има формата на CSS: селектори, фигурни скоби, каскада по специфичност.

## Стилов лист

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

Декларациите са полетата на [`Style`](../../reference/navkit/style.md#style) -- `fg`, `bg`, `bold`, `dim`, `italic`,
`underline`, `reverse`, `strike` -- или свойство, което уиджетът декларира (вижте по-долу). Стойностите са литерали:

| Вид | Изписване |
|---|---|
| именуван цвят | `black` ... `light_gray`, `dark_gray` ... `white` (шестнадесетте имена от VGA) |
| индекс в палитрата | от `0` до `255` |
| истински цвят (true colour) | `#0088ff`, `rgb(0, 136, 255)` |
| собственият на терминала | `default` (за `fg` и `bg`) |
| флаг | `true`, `false` |
| променлива | `$name` |

Непознато свойство, нечетима стойност или недефинирана променлива е грешка, която посочва реда.

## Селектори

| Селектор | Съвпада с |
|---|---|
| `Panel` | уиджет, чийто клас или базов клас се казва `Panel` |
| `.default` | уиджет с този клас в `classes` |
| `:focused` | уиджет, чийто атрибут с това име е истина (`focused`, `focus_within`, `hovered`, `inert` или който и да е ваш реактивен атрибут) |
| `:not(.hidden)` | отрицанието на съставен селектор |
| `#clock` | уиджет, чието `name` е `clock` |
| `Panel::row` | *част*, която уиджетът рисува, а не уиджет |
| `Dialog Button`, `Dialog > Button` | потомък, пряк потомък (дете) |

Специфичността е като в CSS: първо имената, после класовете и състоянията, после типовете. При равенство печели
правилото, заредено по-късно. Няма `!important`.

`#name` съвпада с реактивното [`Widget.name`](../../reference/navkit/widget.md#widgetname), а не с `id` от
маркирането. Уиджет, който правило посочва по име, трябва да има `name: "clock"` в маркирането си.

## Каскадата

[`style`](../../reference/navkit/widget.md#widgetstyle) на уиджета е изчислявана стойност, в този ред:

1. стилът на родителя (всяко поле на `Style` се наследява),
2. съвпадащите правила,
3. собственият [`inline_style`](../../reference/navkit/widget.md#widgetinline_style) на уиджета.

Уиджет, за който стиловият лист не казва нищо, изглежда като контейнера си. На `style` не може да се присвоява;
променете стила на отделен уиджет чрез неговия вграден стил или като му зададете клас:

```python
widget.merge_style("bg: red")        # overlays one property, keeps the rest
widget.inline_style = "fg: white; bold: true"  # replaces the inline style
widget.add_class("warning")          # matches .warning rules
widget.remove_class("warning")
```

Стилът се обновява само от реактивни атрибути: `:state`, който чете обикновен атрибут, съвпада веднъж и никога повече.

## Части

Това, което уиджетът рисува и което не е самостоятелен уиджет -- редовете на списък, заглавието на рамка, -- е част.
Уиджетът декларира частите си и предава техните състояния, когато рисува.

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

- `part_style(part, *, classes=(), **states)` приема класовете и състоянията на частта; броят се само състоянията с
  истинна стойност.
- Частта наследява собствения стил на уиджета; собствено състояние или клас на уиджета може да стесни частта:
  `Panel:active::row`, `EditWindow.modified::title`.
- Име на част, което уиджетът не изброява в `parts`, хвърля изключение при първото изрисуване.
- Определяйте стила на частта веднъж на ред или на кадър, а не за всяка клетка.

## Свойства на стила

Настройка, която не е цвят -- рамка, набор от знаци, -- е
[`StyleProperty`](../../reference/navkit/stylesheet.md#styleproperty), декларирано в уиджета, който я чете.
Стойността по подразбиране задава типа; `values` ограничава ключовата дума до определен речник. Тези свойства не се
наследяват.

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

Четенето на свойство на стила дава отговора на каскадата; присвояването на стойност хвърля изключение. Стилов лист,
който посочва свойство, недекларирано от никой импортиран уиджет, се отхвърля, затова **стиловият лист се анализира,
след като уиджетите, които стилизира, са импортирани**. `Widget.border` (`single`, `double`, ...) и `Widget.caret`
(формата на курсора) са декларирани във всеки уиджет.

## В маркирането

Блокът `style:` на компонента е неговият вграден стил, в граматиката на стойностите на самия стилов лист, включително
променливите:

```nml
from navkit.widget import Widget

StatusLine(Widget):
    name: "status"
    style:
        fg: black
        bg: $accent
```

## Зареждане на стилови листове и теми

[`parse(text)`](../../reference/navkit/stylesheet.md#parse) чете един стилов лист;
[`read(*paths)`](../../reference/navkit/stylesheet.md#read) и [`load(pairs)`](../../reference/navkit/stylesheet.md#load)
сливат няколко подред. Първо се сливат променливите от всички тях, като по-късните печелят, така че темата е стилов
лист с дефиниции на променливи, зареден след правилата.

```python
from navkit.stylesheet import read

app.stylesheet = read("app.nss", "themes/dark.nss")  # reactive: the next frame repaints in the new colours
```

Уиджетът може да донесе собствен стилов лист в [`stylesheet`](../../reference/navkit/widget.md#widgetstylesheet),
който тогава управлява него и поддървото му вместо този на приложението.

Правилата на Navigator са в `navigator/styles/navigator.nss` (заедно с `attributes.nss`); всяка тема в
`navigator/styles/themes/` дефинира променливите. `load_scheme(theme)` в `navigator/lib/appearance/scheme.py`
импортира уиджетите и ги чете подред:

```python
from navigator.lib.appearance.scheme import load_scheme

app.stylesheet = load_scheme("nord")
```

`--theme NAME` избира тема при стартиране, а `--list-themes` изброява имената им; палитрите на потребителя от
*Опции > Цветове* и записаните теми се пазят до `navigator.ini`.
