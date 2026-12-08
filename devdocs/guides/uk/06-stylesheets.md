<!-- source: 315cf2589486 -->
# Таблиці стилів

Кольори ніколи не записують у коді. Віджет малює за допомогою `self.style` або `self.part_style(...)`, а таблиця стилів
`.nss` визначає, що це таке. Формою мова схожа на CSS: селектори, фігурні дужки, каскад за специфічністю.

## Як виглядає таблиця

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

Оголошення — це поля [`Style`](../../reference/navkit/style.md#style) (`fg`, `bg`, `bold`, `dim`, `italic`,
`underline`, `reverse`, `strike`) або властивість, яку оголошує віджет (див. нижче). Значення — це літерали:

| Вид | Запис |
|---|---|
| іменований колір | `black` ... `light_gray`, `dark_gray` ... `white` (шістнадцять назв VGA) |
| індекс палітри | від `0` до `255` |
| повний колір (true colour) | `#0088ff`, `rgb(0, 136, 255)` |
| власний колір термінала | `default` (для `fg` і `bg`) |
| прапорець | `true`, `false` |
| змінна | `$name` |

Невідома властивість, значення, яке не вдається прочитати, або невизначена змінна — це помилка із зазначенням рядка.

## Селектори

| Селектор | Відповідає |
|---|---|
| `Panel` | віджету, чий клас або базовий клас має ім'я `Panel` |
| `.default` | віджету з цим класом у `classes` |
| `:focused` | віджету, чий атрибут із цим ім'ям істинний (`focused`, `focus_within`, `hovered`, `inert` або будь-який ваш реактивний атрибут) |
| `:not(.hidden)` | запереченню складеного селектора |
| `#clock` | віджету, чий `name` дорівнює `clock` |
| `Panel::row` | *частині*, яку малює віджет, а не віджету |
| `Dialog Button`, `Dialog > Button` | нащадку, дочірньому віджету |

Специфічність така сама, як у CSS: спершу імена, потім класи та стани, потім типи. За рівності перемагає правило,
завантажене пізніше. `!important` немає.

`#name` відповідає реактивному [`Widget.name`](../../reference/navkit/widget.md#widgetname), а не `id` у розмітці.
Віджетові, якого називає правило, потрібен `name: "clock"` у його розмітці.

## Каскад

[`style`](../../reference/navkit/widget.md#widgetstyle) віджета обчислюється в такому порядку:

1. стиль батьківського віджета (успадковується кожне поле `Style`),
2. правила, що відповідають,
3. власний [`inline_style`](../../reference/navkit/widget.md#widgetinline_style) віджета.

Віджет, про який таблиця нічого не каже, виглядає так само, як його контейнер. `style` не можна присвоїти; змінюйте
стиль окремого віджета через його вбудований стиль або позначивши його класом:

```python
widget.merge_style("bg: red")        # overlays one property, keeps the rest
widget.inline_style = "fg: white; bold: true"  # replaces the inline style
widget.add_class("warning")          # matches .warning rules
widget.remove_class("warning")
```

Стиль оновлюють лише реактивні атрибути: `:state`, що читає звичайний атрибут, спрацює один раз і більше ніколи.

## Частини

Те, що віджет малює, але що не є окремим віджетом (рядки списку, заголовок рамки), — це частина. Віджет оголошує свої
частини й передає їхні стани, коли малює.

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

- `part_style(part, *, classes=(), **states)` приймає класи та стани частини; враховуються лише істинні стани.
- Частина успадковує власний стиль віджета; власний стан або клас віджета може звузити частину:
  `Panel:active::row`, `EditWindow.modified::title`.
- Ім'я частини, якого віджет не перелічив у `parts`, викидає виняток під час першого малювання.
- Обчислюйте стиль частини один раз на рядок чи кадр, а не для кожної комірки.

## Властивості стилю

Налаштування, яке не є кольором (рамка, набір символів), — це
[`StyleProperty`](../../reference/navkit/stylesheet.md#styleproperty), оголошена на віджеті, що її читає. Значення за
замовчуванням задає тип; `values` обмежує ключове слово словником. Такі властивості не успадковуються.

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

Читання властивості стилю дає відповідь каскаду; присвоєння викидає виняток. Таблицю, яка називає властивість, що її
не оголошує жоден імпортований віджет, відхиляють, тож **таблицю розбирають після того, як імпортовано віджети, які
вона стилізує**. `Widget.border` (`single`, `double`, ...) і `Widget.caret` (форма курсора) оголошено на кожному
віджеті.

## У розмітці

Блок `style:` компонента — це його вбудований стиль, записаний у граматиці значень самої таблиці, разом зі змінними:

```nml
from navkit.widget import Widget

StatusLine(Widget):
    name: "status"
    style:
        fg: black
        bg: $accent
```

## Завантаження таблиць і тем

[`parse(text)`](../../reference/navkit/stylesheet.md#parse) читає одну таблицю;
[`read(*paths)`](../../reference/navkit/stylesheet.md#read) і [`load(pairs)`](../../reference/navkit/stylesheet.md#load)
зливають кілька по черзі. Спершу зливаються змінні з усіх таблиць, і пізніші перемагають, тож тема — це таблиця
визначень змінних, завантажена після правил.

```python
from navkit.stylesheet import read

app.stylesheet = read("app.nss", "themes/dark.nss")  # reactive: the next frame repaints in the new colours
```

Віджет може принести власну таблицю у [`stylesheet`](../../reference/navkit/widget.md#widgetstylesheet), і тоді вона
керує ним і його піддеревом замість таблиці застосунку.

Правила Navigator — це `navigator/styles/navigator.nss` (разом з `attributes.nss`); кожна тема в
`navigator/styles/themes/` визначає змінні. `load_scheme(theme)` у `navigator/lib/appearance/scheme.py` імпортує
віджети й читає їх по черзі:

```python
from navigator.lib.appearance.scheme import load_scheme

app.stylesheet = load_scheme("nord")
```

`--theme NAME` вибирає тему під час запуску, а `--list-themes` перелічує їх; палітри користувача з
*Налаштування > Кольори* і збережені теми лежать поруч із `navigator.ini`.
