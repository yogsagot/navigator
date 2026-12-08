<!-- source: 315cf2589486 -->
# Stylesheets

Farver skrives aldrig i koden. En widget tegner med `self.style` eller `self.part_style(...)`, og et `.nss`-stylesheet
siger, hvad de er. Sproget har form som CSS: selektorer, krøllede parenteser og en kaskade efter specificitet.

## Et stylesheet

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

Erklæringerne er felterne i [`Style`](../../reference/navkit/style.md#style) -- `fg`, `bg`, `bold`, `dim`, `italic`,
`underline`, `reverse`, `strike` -- eller en egenskab, som en widget erklærer (se nedenfor). Værdierne er literaler:

| Slags | Skrivemåde |
|---|---|
| navngiven farve | `black` ... `light_gray`, `dark_gray` ... `white` (de seksten VGA-navne) |
| paletindeks | `0` til `255` |
| ægte farve (true colour) | `#0088ff`, `rgb(0, 136, 255)` |
| terminalens egen | `default` (på `fg` og `bg`) |
| flag | `true`, `false` |
| variabel | `$name` |

En ukendt egenskab, en ulæselig værdi eller en udefineret variabel er en fejl, der angiver linjen.

## Selektorer

| Selektor | Matcher |
|---|---|
| `Panel` | en widget, hvis klasse eller en af dens basisklasser hedder `Panel` |
| `.default` | en widget med den klasse i `classes` |
| `:focused` | en widget, hvis attribut med det navn er sand (`focused`, `focus_within`, `hovered`, `inert` eller enhver af dine egne reaktive attributter) |
| `:not(.hidden)` | negationen af en sammensat selektor |
| `#clock` | en widget, hvis `name` er `clock` |
| `Panel::row` | en *del*, som widgetten tegner, ikke en widget |
| `Dialog Button`, `Dialog > Button` | efterkommer, barn |

Specificiteten er som i CSS: navne, derefter klasser og tilstande, derefter typer. Ved lighed vinder den regel, der
blev indlæst senest. Der findes ingen `!important`.

`#name` matcher den reaktive [`Widget.name`](../../reference/navkit/widget.md#widgetname), ikke et `id` i markup. En
widget, som en regel nævner, skal have `name: "clock"` i sin markup.

## Kaskaden

En widgets [`style`](../../reference/navkit/widget.md#widgetstyle) er en beregnet værdi i denne rækkefølge:

1. forælderens stil (alle felter i `Style` nedarves),
2. de matchende regler,
3. widgettens egen [`inline_style`](../../reference/navkit/widget.md#widgetinline_style).

En widget, som stylesheetet intet siger om, ser ud som sin beholder. `style` kan ikke tildeles; giv en enkelt widget
en ny stil gennem dens inline-stil eller ved at give den en klasse:

```python
widget.merge_style("bg: red")        # overlays one property, keeps the rest
widget.inline_style = "fg: white; bold: true"  # replaces the inline style
widget.add_class("warning")          # matches .warning rules
widget.remove_class("warning")
```

Kun reaktive attributter giver en ny stil: en `:state`, der læser en almindelig attribut, matcher én gang og aldrig
igen.

## Dele

Det, en widget tegner, som ikke er en selvstændig widget -- en listes rækker, en rammes titel -- er en del. Widgetten
erklærer sine dele og giver deres tilstande med, når den tegner.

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

- `part_style(part, *, classes=(), **states)` tager delens klasser og tilstande; kun sande tilstande tæller.
- En del nedarver fra widgettens egen stil; widgettens egen tilstand eller klasse kan indsnævre en del:
  `Panel:active::row`, `EditWindow.modified::title`.
- Et delnavn, som widgetten ikke opfører i `parts`, rejser en undtagelse ved første tegning.
- Slå en del op én gang pr. række eller frame, ikke pr. celle.

## Stilegenskaber

En indstilling, der ikke er en farve -- en kant, et sæt tegn -- er en
[`StyleProperty`](../../reference/navkit/stylesheet.md#styleproperty), der erklæres på den widget, som læser den.
Standardværdien giver typen; `values` begrænser et nøgleord til et ordforråd. Disse nedarves ikke.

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

At læse en stilegenskab giver kaskadens svar; at tildele en rejser en undtagelse. Et stylesheet, der nævner en
egenskab, som ingen importeret widget erklærer, afvises, så **et stylesheet fortolkes, efter at de widgets, det
styler, er importeret**. `Widget.border` (`single`, `double`, ...) og `Widget.caret` (markørens form) er erklæret på
alle widgets.

## I markup

En komponents `style:`-blok er dens inline-stil i stylesheetets egen værdigrammatik, variabler medregnet:

```nml
from navkit.widget import Widget

StatusLine(Widget):
    name: "status"
    style:
        fg: black
        bg: $accent
```

## Indlæsning af stylesheets og temaer

[`parse(text)`](../../reference/navkit/stylesheet.md#parse) læser ét stylesheet;
[`read(*paths)`](../../reference/navkit/stylesheet.md#read) og [`load(pairs)`](../../reference/navkit/stylesheet.md#load)
fletter flere i rækkefølge. Variablerne fra dem alle flettes først, og de senere vinder, så et tema er et stylesheet
med variabeldefinitioner, der indlæses efter reglerne.

```python
from navkit.stylesheet import read

app.stylesheet = read("app.nss", "themes/dark.nss")  # reactive: the next frame repaints in the new colours
```

En widget kan medbringe sit eget stylesheet i [`stylesheet`](../../reference/navkit/widget.md#widgetstylesheet), som
så styrer den og dens undertræ i stedet for applikationens.

Navigators regler er `navigator/styles/navigator.nss` (med `attributes.nss`); hvert tema i
`navigator/styles/themes/` definerer variablerne. `load_scheme(theme)` i `navigator/lib/appearance/scheme.py`
importerer widgets og læser dem i rækkefølge:

```python
from navigator.lib.appearance.scheme import load_scheme

app.stylesheet = load_scheme("nord")
```

`--theme NAME` vælger et ved start, og `--list-themes` nævner dem; brugerens paletter fra *Valg > Farver* og gemte
temaer ligger ved siden af `navigator.ini`.
