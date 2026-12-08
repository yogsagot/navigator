<!-- source: 315cf2589486 -->
# Formatmallar

Färger skrivs aldrig i kod. En widget ritar med `self.style` eller `self.part_style(...)`, och en `.nss`-formatmall
säger vad de är. Språket har CSS form: selektorer, klammerparenteser och en kaskad efter specificitet.

## En formatmall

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

Deklarationerna är fälten i [`Style`](../../reference/navkit/style.md#style) -- `fg`, `bg`, `bold`, `dim`, `italic`,
`underline`, `reverse`, `strike` -- eller en egenskap som en widget deklarerar (se nedan). Värdena är literaler:

| Slag | Skrivsätt |
|---|---|
| namngiven färg | `black` ... `light_gray`, `dark_gray` ... `white` (de sexton VGA-namnen) |
| palettindex | `0` till `255` |
| fullfärg (true colour) | `#0088ff`, `rgb(0, 136, 255)` |
| terminalens egen | `default` (på `fg` och `bg`) |
| flagga | `true`, `false` |
| variabel | `$name` |

En okänd egenskap, ett oläsbart värde eller en odefinierad variabel är ett fel som anger raden.

## Selektorer

| Selektor | Matchar |
|---|---|
| `Panel` | en widget vars klass, eller en basklass, heter `Panel` |
| `.default` | en widget som har den klassen i `classes` |
| `:focused` | en widget vars attribut med det namnet är sant (`focused`, `focus_within`, `hovered`, `inert` eller något eget reaktivt attribut) |
| `:not(.hidden)` | negationen av en sammansatt selektor |
| `#clock` | en widget vars `name` är `clock` |
| `Panel::row` | en *del* som widgeten ritar, inte en widget |
| `Dialog Button`, `Dialog > Button` | ättling, barn |

Specificiteten är densamma som i CSS: namn, sedan klasser och tillstånd, sedan typer. Vid lika vinner regeln som
laddades senare. Det finns ingen `!important`.

`#name` matchar det reaktiva [`Widget.name`](../../reference/navkit/widget.md#widgetname), inte ett `id` i
märkspråket. En widget som en regel namnger behöver `name: "clock"` i sin markup.

## Kaskaden

En widgets [`style`](../../reference/navkit/widget.md#widgetstyle) beräknas i denna ordning:

1. förälderns stil (varje fält i `Style` ärvs),
2. de regler som matchar,
3. widgetens egen [`inline_style`](../../reference/navkit/widget.md#widgetinline_style).

En widget som formatmallen inte säger något om ser ut som sin behållare. `style` kan inte tilldelas; ge en enskild
widget en ny stil genom dess inline-stil, eller genom att märka den med en klass:

```python
widget.merge_style("bg: red")        # overlays one property, keeps the rest
widget.inline_style = "fg: white; bold: true"  # replaces the inline style
widget.add_class("warning")          # matches .warning rules
widget.remove_class("warning")
```

Bara reaktiva attribut ger ny stil: ett `:state` som läser ett vanligt attribut matchar en gång och aldrig igen.

## Delar

Det som en widget ritar men som inte är en egen widget -- en listas rader, en rams titel -- är en del. Widgeten
deklarerar sina delar och skickar med deras tillstånd när den ritar.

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

- `part_style(part, *, classes=(), **states)` tar delens klasser och tillstånd; bara sanna tillstånd räknas.
- En del ärver från widgetens egen stil; widgetens eget tillstånd eller klass kan avgränsa en del:
  `Panel:active::row`, `EditWindow.modified::title`.
- Ett delnamn som widgeten inte listar i `parts` kastar ett undantag vid den första ritningen.
- Slå upp en del en gång per rad eller bildruta, inte per cell.

## Stilegenskaper

En inställning som inte är en färg -- en ram, en uppsättning tecken -- är en
[`StyleProperty`](../../reference/navkit/stylesheet.md#styleproperty) som deklareras på den widget som läser den.
Standardvärdet anger typen; `values` begränsar ett nyckelord till ett ordförråd. De ärvs inte.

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

Att läsa en stilegenskap ger kaskadens svar; att tilldela en kastar ett undantag. En formatmall som namnger en
egenskap som ingen importerad widget deklarerar avvisas, så **en formatmall tolkas efter att widgetarna den stilsätter
har importerats**. `Widget.border` (`single`, `double`, ...) och `Widget.caret` (markörens form) är deklarerade på
varje widget.

## I märkspråket

En komponents `style:`-block är dess inline-stil, i formatmallens egen värdegrammatik, variabler inräknade:

```nml
from navkit.widget import Widget

StatusLine(Widget):
    name: "status"
    style:
        fg: black
        bg: $accent
```

## Att ladda formatmallar och teman

[`parse(text)`](../../reference/navkit/stylesheet.md#parse) läser en formatmall;
[`read(*paths)`](../../reference/navkit/stylesheet.md#read) och [`load(pairs)`](../../reference/navkit/stylesheet.md#load)
slår samman flera i tur och ordning. Variablerna från dem alla slås samman först, de senare vinner, så ett tema är en
formatmall med variabeldefinitioner som laddas efter reglerna.

```python
from navkit.stylesheet import read

app.stylesheet = read("app.nss", "themes/dark.nss")  # reactive: the next frame repaints in the new colours
```

En widget kan ta med sin egen formatmall i [`stylesheet`](../../reference/navkit/widget.md#widgetstylesheet), som då
styr den och dess underträd i stället för programmets.

Navigators regler finns i `navigator/styles/navigator.nss` (med `attributes.nss`); varje tema i
`navigator/styles/themes/` definierar variablerna. `load_scheme(theme)` i `navigator/lib/appearance/scheme.py`
importerar widgetarna och läser dem i ordning:

```python
from navigator.lib.appearance.scheme import load_scheme

app.stylesheet = load_scheme("nord")
```

`--theme NAME` väljer ett vid starten och `--list-themes` räknar upp dem; användarens paletter från
*Alternativ > Färger* och sparade teman ligger bredvid `navigator.ini`.
