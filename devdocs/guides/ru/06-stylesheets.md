<!-- source: 315cf2589486 -->
# Таблицы стилей

Цвета никогда не пишутся в коде. Виджет рисует с помощью `self.style` или `self.part_style(...)`, а таблица стилей
`.nss` говорит, что это такое. По форме язык — это CSS: селекторы, фигурные скобки, каскад по специфичности.

## Как выглядит таблица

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

Объявления — это поля [`Style`](../../reference/navkit/style.md#style): `fg`, `bg`, `bold`, `dim`, `italic`,
`underline`, `reverse`, `strike`, — или свойство, которое объявляет виджет (см. ниже). Значения — литералы:

| Вид | Запись |
|---|---|
| именованный цвет | `black` ... `light_gray`, `dark_gray` ... `white` (шестнадцать имён VGA) |
| индекс палитры | от `0` до `255` |
| true color | `#0088ff`, `rgb(0, 136, 255)` |
| собственный цвет терминала | `default` (в `fg` и `bg`) |
| флаг | `true`, `false` |
| переменная | `$name` |

Неизвестное свойство, нечитаемое значение или неопределённая переменная — ошибка с указанием строки.

## Селекторы

| Селектор | Соответствует |
|---|---|
| `Panel` | виджету, класс или базовый класс которого называется `Panel` |
| `.default` | виджету, у которого этот класс есть в `classes` |
| `:focused` | виджету, у которого атрибут с этим именем истинен (`focused`, `focus_within`, `hovered`, `inert` или любой ваш реактивный атрибут) |
| `:not(.hidden)` | отрицанию составного селектора |
| `#clock` | виджету, у которого `name` — `clock` |
| `Panel::row` | *части*, которую рисует виджет, а не виджету |
| `Dialog Button`, `Dialog > Button` | потомку, дочернему виджету |

Специфичность — как в CSS: имена, затем классы и состояния, затем типы. При равенстве побеждает правило, загруженное
позже. `!important` нет.

`#name` сопоставляется с реактивным [`Widget.name`](../../reference/navkit/widget.md#widgetname), а не с `id` из
разметки. Виджету, которого называет правило, нужен `name: "clock"` в его разметке.

## Каскад

[`style`](../../reference/navkit/widget.md#widgetstyle) виджета вычисляется в таком порядке:

1. стиль родителя (каждое поле `Style` наследуется),
2. подходящие правила,
3. собственный [`inline_style`](../../reference/navkit/widget.md#widgetinline_style) виджета.

Виджет, о котором таблица ничего не говорит, выглядит как его контейнер. `style` нельзя присвоить; меняйте стиль
отдельного виджета через его встроенный стиль или пометив его классом:

```python
widget.merge_style("bg: red")        # overlays one property, keeps the rest
widget.inline_style = "fg: white; bold: true"  # replaces the inline style
widget.add_class("warning")          # matches .warning rules
widget.remove_class("warning")
```

Стиль меняют только реактивные атрибуты: `:state`, читающий обычный атрибут, совпадает один раз и больше никогда.

## Части

То, что виджет рисует и что не является отдельным виджетом, — строки списка, заголовок рамки, — это часть. Виджет
объявляет свои части и передаёт их состояния при отрисовке.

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

- `part_style(part, *, classes=(), **states)` принимает классы и состояния части; учитываются только истинные
  состояния.
- Часть наследует собственный стиль виджета; собственное состояние или класс виджета может сузить часть:
  `Panel:active::row`, `EditWindow.modified::title`.
- Имя части, которого виджет не перечислил в `parts`, выбрасывает исключение при первой отрисовке.
- Получайте стиль части один раз на строку или кадр, а не на каждую ячейку.

## Свойства стиля

Параметр, который не является цветом, — рамка, набор символов, — это
[`StyleProperty`](../../reference/navkit/stylesheet.md#styleproperty), объявленное в виджете, который его читает.
Значение по умолчанию задаёт тип; `values` ограничивает ключевое слово словарём. Такие свойства не наследуются.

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

Чтение свойства стиля даёт ответ каскада; присваивание выбрасывает исключение. Таблица, называющая свойство, которое
не объявляет ни один импортированный виджет, отвергается, поэтому **таблица разбирается после того, как
импортированы виджеты, которые она оформляет**. `Widget.border` (`single`, `double`, ...) и `Widget.caret` (форма
курсора) объявлены у каждого виджета.

## В разметке

Блок `style:` компонента — это его встроенный стиль в грамматике значений самой таблицы, включая переменные:

```nml
from navkit.widget import Widget

StatusLine(Widget):
    name: "status"
    style:
        fg: black
        bg: $accent
```

## Загрузка таблиц и тем

[`parse(text)`](../../reference/navkit/stylesheet.md#parse) читает одну таблицу;
[`read(*paths)`](../../reference/navkit/stylesheet.md#read) и [`load(pairs)`](../../reference/navkit/stylesheet.md#load)
объединяют несколько по порядку. Сначала объединяются переменные из всех них, причём более поздние побеждают, поэтому
тема — это таблица определений переменных, загружаемая после правил.

```python
from navkit.stylesheet import read

app.stylesheet = read("app.nss", "themes/dark.nss")  # reactive: the next frame repaints in the new colours
```

Виджет может принести собственную таблицу в [`stylesheet`](../../reference/navkit/widget.md#widgetstylesheet), и
тогда она управляет им и его поддеревом вместо таблицы приложения.

Правила Navigator — это `navigator/styles/navigator.nss` (вместе с `attributes.nss`); каждая тема в
`navigator/styles/themes/` определяет переменные. `load_scheme(theme)` в `navigator/lib/appearance/scheme.py`
импортирует виджеты и читает их по порядку:

```python
from navigator.lib.appearance.scheme import load_scheme

app.stylesheet = load_scheme("nord")
```

`--theme NAME` выбирает тему при запуске, а `--list-themes` перечисляет их; палитры пользователя
из *Настройки > Цвета* и сохранённые темы лежат рядом с `navigator.ini`.
