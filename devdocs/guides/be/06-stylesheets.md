<!-- source: 315cf2589486 -->
# Табліцы стыляў

Колеры ніколі не пішуцца ў кодзе. Віджэт малюе з `self.style` або `self.part_style(...)`, а табліца стыляў `.nss`
кажа, што гэта такое. Мова па форме — CSS: селектары, фігурныя дужкі, каскад па спецыфічнасці.

## Табліца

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

Аб'явы — гэта палі [`Style`](../../reference/navkit/style.md#style): `fg`, `bg`, `bold`, `dim`, `italic`,
`underline`, `reverse`, `strike` — або ўласцівасць, якую абвяшчае віджэт (гл. ніжэй). Значэнні — літаралы:

| Від | Запіс |
|---|---|
| найменны колер | `black` ... `light_gray`, `dark_gray` ... `white` (шаснаццаць імёнаў VGA) |
| індэкс палітры | ад `0` да `255` |
| сапраўдны колер | `#0088ff`, `rgb(0, 136, 255)` |
| уласны колер тэрмінала | `default` (для `fg` і `bg`) |
| сцяг | `true`, `false` |
| зменная | `$name` |

Невядомая ўласцівасць, нечытэльнае значэнне або невызначаная зменная — памылка, якая называе радок.

## Селектары

| Селектар | Адпавядае |
|---|---|
| `Panel` | віджэту, клас якога або базавы клас называецца `Panel` |
| `.default` | віджэту з гэтым класам у `classes` |
| `:focused` | віджэту, у якога атрыбут з такім імем ісцінны (`focused`, `focus_within`, `hovered`, `inert` або любы ваш рэактыўны атрыбут) |
| `:not(.hidden)` | адмаўленню састаўнога селектара |
| `#clock` | віджэту, `name` якога — `clock` |
| `Panel::row` | *частцы*, якую малюе віджэт, а не віджэту |
| `Dialog Button`, `Dialog > Button` | нашчадку, даччынаму элементу |

Спецыфічнасць — як у CSS: імёны, потым класы і станы, потым тыпы. Пры роўнасці перамагае правіла, загружанае
пазней. `!important` няма.

`#name` адпавядае рэактыўнаму [`Widget.name`](../../reference/navkit/widget.md#widgetname), а не `id` з разметкі.
Віджэту, які называе правіла, патрэбны `name: "clock"` у разметцы.

## Каскад

[`style`](../../reference/navkit/widget.md#widgetstyle) віджэта — вылічальнае значэнне, у такім парадку:

1. стыль бацькі (успадкоўваецца кожнае поле `Style`),
2. адпаведныя правілы,
3. уласны [`inline_style`](../../reference/navkit/widget.md#widgetinline_style) віджэта.

Віджэт, пра які табліца нічога не кажа, выглядае як яго кантэйнер. `style` нельга прысвоіць; змяніце стыль
асобнага віджэта праз яго ўбудаваны стыль або пазначыўшы яго класам:

```python
widget.merge_style("bg: red")        # overlays one property, keeps the rest
widget.inline_style = "fg: white; bold: true"  # replaces the inline style
widget.add_class("warning")          # matches .warning rules
widget.remove_class("warning")
```

Стыль змяняюць толькі рэактыўныя атрыбуты: `:state`, які чытае звычайны атрыбут, адпавядае адзін раз і больш ніколі.

## Часткі

Тое, што віджэт малюе і што не з'яўляецца асобным віджэтам — радкі спісу, загаловак рамкі, — гэта частка. Віджэт
абвяшчае свае часткі і перадае іх станы, калі малюе.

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

- `part_style(part, *, classes=(), **states)` прымае класы і станы часткі; улічваюцца толькі ісцінныя станы.
- Частка ўспадкоўвае ўласны стыль віджэта; уласны стан або клас віджэта можа звузіць частку:
  `Panel:active::row`, `EditWindow.modified::title`.
- Імя часткі, якой віджэт не пералічвае ў `parts`, выклікае выключэнне пры першым маляванні.
- Вызначайце частку адзін раз на радок або кадр, а не на кожную ячэйку.

## Уласцівасці стылю

Налада, якая не з'яўляецца колерам, — рамка, набор сімвалаў, — гэта
[`StyleProperty`](../../reference/navkit/stylesheet.md#styleproperty), абвешчаная на віджэце, які яе чытае. Значэнне
па змаўчанні задае тып; `values` абмяжоўвае ключавое слова слоўнікам. Яны не ўспадкоўваюцца.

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

Чытанне ўласцівасці стылю дае адказ каскаду; прысвойванне выклікае выключэнне. Табліца, якая называе ўласцівасць,
што не абвяшчае ніводны імпартаваны віджэт, адхіляецца, таму **табліца разбіраецца пасля таго, як імпартаваны
віджэты, якія яна стылізуе**. `Widget.border` (`single`, `double`, ...) і `Widget.caret` (форма курсора) абвешчаныя
на кожным віджэце.

## У разметцы

Блок `style:` кампанента — гэта яго ўбудаваны стыль, з той жа граматыкай значэнняў, што і ў табліцы, уключна са
зменнымі:

```nml
from navkit.widget import Widget

StatusLine(Widget):
    name: "status"
    style:
        fg: black
        bg: $accent
```

## Загрузка табліц і тэм

[`parse(text)`](../../reference/navkit/stylesheet.md#parse) чытае адну табліцу;
[`read(*paths)`](../../reference/navkit/stylesheet.md#read) і [`load(pairs)`](../../reference/navkit/stylesheet.md#load)
аб'ядноўваюць некалькі па парадку. Спачатку аб'ядноўваюцца зменныя з усіх, пазнейшыя перамагаюць, таму тэма — гэта
табліца азначэнняў зменных, загружаная пасля правіл.

```python
from navkit.stylesheet import read

app.stylesheet = read("app.nss", "themes/dark.nss")  # reactive: the next frame repaints in the new colours
```

Віджэт можа прынесці ўласную табліцу ў [`stylesheet`](../../reference/navkit/widget.md#widgetstylesheet), і тады яна
кіруе ім і яго паддрэвам замест табліцы праграмы.

Правілы Navigator — гэта `navigator/styles/navigator.nss` (з `attributes.nss`); кожная тэма ў
`navigator/styles/themes/` вызначае зменныя. `load_scheme(theme)` у `navigator/lib/appearance/scheme.py` імпартуе
віджэты і чытае іх па парадку:

```python
from navigator.lib.appearance.scheme import load_scheme

app.stylesheet = load_scheme("nord")
```

`--theme NAME` выбірае тэму пры запуску, а `--list-themes` пералічвае іх; палітры карыстальніка з *Параметры >
Колеры* і захаваныя тэмы ляжаць побач з `navigator.ini`.
