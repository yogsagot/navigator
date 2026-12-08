<!-- source: 315cf2589486 -->
# Стильдер кестелері

Түстер кодта ешқашан жазылмайды. Виджет `self.style` немесе `self.part_style(...)` арқылы сызады, ал олардың не
екенін `.nss` стильдер кестесі айтады. Тілдің пішіні CSS сияқты: селекторлар, фигуралық жақшалар, ерекшелік
бойынша каскад.

## Кесте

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

Жариялаулар — [`Style`](../../reference/navkit/style.md#style) өрістері (`fg`, `bg`, `bold`, `dim`, `italic`,
`underline`, `reverse`, `strike`) немесе виджет жариялайтын қасиет (төменде). Мәндер — литералдар:

| Түрі | Жазылуы |
|---|---|
| аталған түс | `black` ... `light_gray`, `dark_gray` ... `white` (VGA-ның он алты атауы) |
| палитра индексі | `0`-ден `255`-ке дейін |
| шынайы түс (true colour) | `#0088ff`, `rgb(0, 136, 255)` |
| терминалдың өз түсі | `default` (`fg` және `bg` үшін) |
| жалауша | `true`, `false` |
| айнымалы | `$name` |

Белгісіз қасиет, оқылмайтын мән немесе анықталмаған айнымалы — жолды атайтын қате.

## Селекторлар

| Селектор | Сәйкес келетіні |
|---|---|
| `Panel` | класы немесе базалық класы `Panel` деп аталатын виджет |
| `.default` | `classes` ішінде осы класы бар виджет |
| `:focused` | осы аттас атрибуты ақиқат болатын виджет (`focused`, `focus_within`, `hovered`, `inert` немесе сіздің кез келген реактивті атрибутыңыз) |
| `:not(.hidden)` | құрама селектордың терісі |
| `#clock` | `name` мәні `clock` болатын виджет |
| `Panel::row` | виджет емес, виджет сызатын *бөлік* |
| `Dialog Button`, `Dialog > Button` | ұрпақ, еншілес |

Ерекшелік CSS-тегідей: алдымен аттар, содан кейін кластар мен күйлер, содан кейін типтер. Тең болса, кейінірек
жүктелген ереже жеңеді. `!important` жоқ.

`#name` белгілеудегі `id`-ге емес, реактивті [`Widget.name`](../../reference/navkit/widget.md#widgetname) атрибутына
сәйкес келеді. Ереже атайтын виджеттің белгілеуінде `name: "clock"` болуы керек.

## Каскад

Виджеттің [`style`](../../reference/navkit/widget.md#widgetstyle) мәні есептелетін мән, ол мына ретпен құралады:

1. ата-ана виджеттің стилі (`Style`-дың әр өрісі мұраланады),
2. сәйкес келетін ережелер,
3. виджеттің өз [`inline_style`](../../reference/navkit/widget.md#widgetinline_style) мәні.

Стильдер кестесі ештеңе айтпайтын виджет өз контейнеріне ұқсап көрінеді. `style` мәнін меншіктеуге болмайды; жеке
виджеттің стилін оның кірістірілген стилі арқылы немесе оған класс тағу арқылы өзгертіңіз:

```python
widget.merge_style("bg: red")        # overlays one property, keeps the rest
widget.inline_style = "fg: white; bold: true"  # replaces the inline style
widget.add_class("warning")          # matches .warning rules
widget.remove_class("warning")
```

Стильді тек реактивті атрибуттар қайта есептетеді: қарапайым атрибутты оқитын `:state` бір рет сәйкес келеді де,
содан кейін ешқашан қайталанбайды.

## Бөліктер

Виджет сызатын, бірақ өзі жеке виджет емес нәрсе — тізімнің жолдары, жақтаудың тақырыбы — бөлік болып табылады.
Виджет өз бөліктерін жариялайды және сызған кезде олардың күйлерін береді.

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

- `part_style(part, *, classes=(), **states)` бөліктің кластары мен күйлерін қабылдайды; тек ақиқат күйлер ғана
  есепке алынады.
- Бөлік виджеттің өз стилінен мұраланады; виджеттің өз күйі немесе класы бөлікті тарылта алады:
  `Panel:active::row`, `EditWindow.modified::title`.
- Виджет `parts` ішінде көрсетпеген бөлік аты бірінші сызу кезінде ерекше жағдай лақтырады.
- Бөлікті әр ұяшық үшін емес, әр жол немесе кадр үшін бір рет есептеңіз.

## Стиль қасиеттері

Түс емес баптау — жиек, таңбалар жиыны — оны оқитын виджетте жарияланған
[`StyleProperty`](../../reference/navkit/stylesheet.md#styleproperty) болып табылады. Әдепкі мән типті береді; `values`
кілт сөзді белгілі бір сөздікпен шектейді. Бұлар мұраланбайды.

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

Стиль қасиетін оқу каскадтың жауабын береді; оған мән меншіктеу ерекше жағдай лақтырады. Ешбір импортталған виджет
жарияламаған қасиетті атайтын кесте қабылданбайды, сондықтан **стильдер кестесі ол стильдейтін виджеттер
импортталғаннан кейін талданады**. `Widget.border` (`single`, `double`, ...) және `Widget.caret` (меңзердің пішіні)
әр виджетте жарияланған.

## Белгілеуде

Компоненттің `style:` блогы — оның кірістірілген стилі, стильдер кестесінің өз мән грамматикасымен, айнымалыларды
қоса:

```nml
from navkit.widget import Widget

StatusLine(Widget):
    name: "status"
    style:
        fg: black
        bg: $accent
```

## Кестелер мен тақырыптарды жүктеу

[`parse(text)`](../../reference/navkit/stylesheet.md#parse) бір кестені оқиды;
[`read(*paths)`](../../reference/navkit/stylesheet.md#read) және
[`load(pairs)`](../../reference/navkit/stylesheet.md#load) бірнешеуін ретімен біріктіреді. Алдымен олардың барлығының
айнымалылары біріктіріледі, кейінгілері жеңеді, сондықтан тақырып дегеніміз — ережелерден кейін жүктелетін айнымалы
анықтамаларының кестесі.

```python
from navkit.stylesheet import read

app.stylesheet = read("app.nss", "themes/dark.nss")  # reactive: the next frame repaints in the new colours
```

Виджет [`stylesheet`](../../reference/navkit/widget.md#widgetstylesheet) ішінде өз кестесін әкеле алады, сонда оны
және оның ішкі ағашын қолданбаның кестесінің орнына сол кесте басқарады.

Navigator-дың ережелері — `navigator/styles/navigator.nss` (`attributes.nss`-пен бірге); `navigator/styles/themes/`
ішіндегі әр тақырып айнымалыларды анықтайды. `navigator/lib/appearance/scheme.py` ішіндегі `load_scheme(theme)`
виджеттерді импорттайды да, кестелерді ретімен оқиды:

```python
from navigator.lib.appearance.scheme import load_scheme

app.stylesheet = load_scheme("nord")
```

`--theme NAME` іске қосу кезінде біреуін таңдайды, ал `--list-themes` оларды атап шығады; пайдаланушының
*Параметрлер > Түстер* палитралары мен сақталған тақырыптары `navigator.ini`-дің жанында тұрады.
