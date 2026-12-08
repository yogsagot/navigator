<!-- source: 315cf2589486 -->
# Стилдер таблицалары

Түстөр эч качан коддо жазылбайт. Виджет `self.style` же `self.part_style(...)` менен тартат, ал эми `.nss` стилдер
таблицасы алар эмне экенин айтат. Тил формасы боюнча CSS'ке окшош: селекторлор, тармал кашаалар, өзгөчөлүк боюнча
каскад.

## Таблица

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

Жарыялоолор -- [`Style`](../../reference/navkit/style.md#style) классынын талаалары (`fg`, `bg`, `bold`, `dim`,
`italic`, `underline`, `reverse`, `strike`) же виджет жарыялаган касиет (төмөндө). Маанилер -- литералдар:

| Түрү | Жазылышы |
|---|---|
| аталган түс | `black` ... `light_gray`, `dark_gray` ... `white` (VGA'нын он алты аты) |
| палитранын индекси | `0` баштап `255` чейин |
| чыныгы түс | `#0088ff`, `rgb(0, 136, 255)` |
| терминалдын өз түсү | `default` (`fg` жана `bg` үчүн) |
| желек | `true`, `false` |
| өзгөрмө | `$name` |

Белгисиз касиет, окулбай турган маани же аныкталбаган өзгөрмө -- сапты атаган ката.

## Селекторлор

| Селектор | Эмнеге дал келет |
|---|---|
| `Panel` | классы же негизги классы `Panel` деп аталган виджет |
| `.default` | `classes` ичинде ошол класс бар виджет |
| `:focused` | ошол аттагы атрибуту чын болгон виджет (`focused`, `focus_within`, `hovered`, `inert` же сиздин каалаган реактивдүү атрибутуңуз) |
| `:not(.hidden)` | курама селектордун тануусу |
| `#clock` | `name` касиети `clock` болгон виджет |
| `Panel::row` | виджет тарткан *бөлүк*, виджет эмес |
| `Dialog Button`, `Dialog > Button` | урпак, бала |

Өзгөчөлүк (specificity) CSS'тегидей: адегенде аттар, анан класстар жана абалдар, андан кийин типтер. Тең болгондо
кийинчерээк жүктөлгөн эреже утат. `!important` жок.

`#name` белгилөөдөгү `id` эмес, реактивдүү [`Widget.name`](../../reference/navkit/widget.md#widgetname) касиетине дал
келет. Эреже атаган виджеттин белгилөөсүндө `name: "clock"` болушу керек.

## Каскад

Виджеттин [`style`](../../reference/navkit/widget.md#widgetstyle) касиети эсептелүүчү маани, ушул тартипте:

1. ата-эненин стили (`Style` классынын бардык талаалары мураска өтөт),
2. дал келген эрежелер,
3. виджеттин өз [`inline_style`](../../reference/navkit/widget.md#widgetinline_style) касиети.

Таблица эч нерсе айтпаган виджет өзүнүн контейнериндей көрүнөт. `style` касиетине маани ыйгарууга болбойт; бир
виджеттин стилин анын ички стили аркылуу же ага класс кошуу менен өзгөртүңүз:

```python
widget.merge_style("bg: red")        # overlays one property, keeps the rest
widget.inline_style = "fg: white; bold: true"  # replaces the inline style
widget.add_class("warning")          # matches .warning rules
widget.remove_class("warning")
```

Стилди реактивдүү атрибуттар гана өзгөртөт: жөнөкөй атрибутту окуган `:state` бир жолу дал келет да, кайра эч качан
дал келбейт.

## Бөлүктөр

Виджет тарткан, бирок өзүнчө виджет болбогон нерсе -- тизменин саптары, алкактын аталышы -- бөлүк болот. Виджет өз
бөлүктөрүн жарыялайт жана тартып жатканда алардын абалдарын берет.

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

- `part_style(part, *, classes=(), **states)` бөлүктүн класстарын жана абалдарын алат; чын маанидеги абалдар гана
  эсептелет.
- Бөлүк виджеттин өз стилинен мураска алат; виджеттин өз абалы же классы бөлүктү тактай алат: `Panel:active::row`,
  `EditWindow.modified::title`.
- Виджет `parts` ичинде көрсөтпөгөн бөлүктүн аты биринчи тартууда өзгөчө кырдаал чыгарат.
- Бөлүктү ар бир уячага эмес, ар бир сапка же кадрга бир жолу аныктаңыз.

## Стил касиеттери

Түс болбогон жөндөө -- чек ара, символдордун жыйындысы -- аны окуган виджетте жарыяланган
[`StyleProperty`](../../reference/navkit/stylesheet.md#styleproperty) болот. Демейки маани типти берет; `values`
ачкыч сөздү белгилүү бир сөздөр менен чектейт. Булар мураска өтпөйт.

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

Стил касиетин окуу каскаддын жообун берет; ага маани ыйгаруу өзгөчө кырдаал чыгарат. Импорттолгон эч бир виджет
жарыялабаган касиетти атаган таблица четке кагылат, ошондуктан **таблица ал стилдеген виджеттер импорттолгондон
кийин талданат**. `Widget.border` (`single`, `double`, ...) жана `Widget.caret` (курсордун формасы) ар бир виджетте
жарыяланган.

## Белгилөөдө

Компоненттин `style:` блогу -- анын ички стили, таблицанын өз маанилер грамматикасында, өзгөрмөлөрү менен кошо:

```nml
from navkit.widget import Widget

StatusLine(Widget):
    name: "status"
    style:
        fg: black
        bg: $accent
```

## Таблицаларды жана темаларды жүктөө

[`parse(text)`](../../reference/navkit/stylesheet.md#parse) бир таблицаны окуйт;
[`read(*paths)`](../../reference/navkit/stylesheet.md#read) жана [`load(pairs)`](../../reference/navkit/stylesheet.md#load)
бир нечесин тартиби менен бириктирет. Алардын баарынын өзгөрмөлөрү адегенде бириктирилет, кийинкилери утат,
ошондуктан тема -- эрежелерден кийин жүктөлгөн өзгөрмөлөрдүн аныктамаларынан турган таблица.

```python
from navkit.stylesheet import read

app.stylesheet = read("app.nss", "themes/dark.nss")  # reactive: the next frame repaints in the new colours
```

Виджет өз таблицасын [`stylesheet`](../../reference/navkit/widget.md#widgetstylesheet) касиетинде ала келе алат, анда
ал тиркеменин таблицасынын ордуна виджеттин өзүн жана анын бутагын башкарат.

Navigator'дун эрежелери -- `navigator/styles/navigator.nss` (`attributes.nss` менен кошо); `navigator/styles/themes/`
ичиндеги ар бир тема өзгөрмөлөрдү аныктайт. `navigator/lib/appearance/scheme.py` ичиндеги `load_scheme(theme)`
виджеттерди импорттойт жана таблицаларды тартиби менен окуйт:

```python
from navigator.lib.appearance.scheme import load_scheme

app.stylesheet = load_scheme("nord")
```

`--theme NAME` баштоодо теманы тандайт, ал эми `--list-themes` аларды атайт; колдонуучунун *Параметрлер > Түстөр*
палитралары жана сакталган темалары `navigator.ini` жанында жатат.
