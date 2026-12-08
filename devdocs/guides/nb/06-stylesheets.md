<!-- source: 315cf2589486 -->
# Stilark

Farger skrives aldri i kode. En widget tegner med `self.style` eller `self.part_style(...)`, og et `.nss`-stilark sier
hva de er. Språket har CSS' form: selektorer, krøllparenteser og en kaskade etter spesifisitet.

## Et stilark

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

Deklarasjonene er feltene til [`Style`](../../reference/navkit/style.md#style) -- `fg`, `bg`, `bold`, `dim`,
`italic`, `underline`, `reverse`, `strike` -- eller en egenskap som en widget deklarerer (se nedenfor). Verdiene er
literaler:

| Type | Skrivemåte |
|---|---|
| navngitt farge | `black` ... `light_gray`, `dark_gray` ... `white` (de seksten VGA-navnene) |
| palettindeks | `0` til `255` |
| ekte farge (true colour) | `#0088ff`, `rgb(0, 136, 255)` |
| terminalens egen | `default` (på `fg` og `bg`) |
| flagg | `true`, `false` |
| variabel | `$name` |

En ukjent egenskap, en verdi som ikke kan leses, eller en udefinert variabel er en feil som oppgir linjen.

## Selektorer

| Selektor | Passer til |
|---|---|
| `Panel` | en widget hvis klasse, eller en baseklasse, heter `Panel` |
| `.default` | en widget med den klassen i `classes` |
| `:focused` | en widget hvis attributt med det navnet er sant (`focused`, `focus_within`, `hovered`, `inert` eller et hvilket som helst av dine reaktive attributter) |
| `:not(.hidden)` | negasjonen av en sammensatt selektor |
| `#clock` | en widget hvis `name` er `clock` |
| `Panel::row` | en *del* som widgeten tegner, ikke en widget |
| `Dialog Button`, `Dialog > Button` | etterkommer, barn |

Spesifisiteten er som i CSS: navn, så klasser og tilstander, så typer. Ved likhet vinner regelen som ble lastet sist.
Det finnes ingen `!important`.

`#name` passer til den reaktive [`Widget.name`](../../reference/navkit/widget.md#widgetname), ikke til en `id` i
markeringen. En widget som en regel navngir, trenger `name: "clock"` i markeringen sin.

## Kaskaden

En widgets [`style`](../../reference/navkit/widget.md#widgetstyle) er beregnet, i denne rekkefølgen:

1. forelderens stil (hvert `Style`-felt arves),
2. reglene som passer,
3. widgetens egen [`inline_style`](../../reference/navkit/widget.md#widgetinline_style).

En widget som stilarket ikke sier noe om, ser ut som beholderen sin. `style` kan ikke tilordnes; gi én enkelt widget
en annen stil gjennom dens innebygde stil, eller ved å merke den med en klasse:

```python
widget.merge_style("bg: red")        # overlays one property, keeps the rest
widget.inline_style = "fg: white; bold: true"  # replaces the inline style
widget.add_class("warning")          # matches .warning rules
widget.remove_class("warning")
```

Bare reaktive attributter gir ny stil: en `:state` som leser et vanlig attributt, passer én gang og aldri igjen.

## Deler

Det en widget tegner som ikke er en egen widget -- radene i en liste, tittelen på en ramme -- er en del. Widgeten
deklarerer delene sine og sender med tilstandene deres når den tegner.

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

- `part_style(part, *, classes=(), **states)` tar delens klasser og tilstander; bare sanne tilstander teller.
- En del arver fra widgetens egen stil; widgetens egen tilstand eller klasse kan snevre inn en del:
  `Panel:active::row`, `EditWindow.modified::title`.
- Et delnavn som widgeten ikke fører opp i `parts`, kaster et unntak ved første tegning.
- Slå opp en del én gang per rad eller bilde, ikke per celle.

## Stilegenskaper

En innstilling som ikke er en farge -- en kantlinje, et sett med tegn -- er en
[`StyleProperty`](../../reference/navkit/stylesheet.md#styleproperty) som deklareres på widgeten som leser den.
Standardverdien gir typen; `values` begrenser et nøkkelord til et ordforråd. Disse arves ikke.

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

Å lese en stilegenskap gir kaskadens svar; å tilordne en kaster et unntak. Et stilark som navngir en egenskap ingen
importert widget deklarerer, avvises, så **et stilark tolkes etter at widgetene det gir stil, er importert**.
`Widget.border` (`single`, `double`, ...) og `Widget.caret` (markørens form) er deklarert på hver widget.

## I markering

En komponents `style:`-blokk er dens innebygde stil, i stilarkets egen verdigrammatikk, variabler medregnet:

```nml
from navkit.widget import Widget

StatusLine(Widget):
    name: "status"
    style:
        fg: black
        bg: $accent
```

## Laste stilark og temaer

[`parse(text)`](../../reference/navkit/stylesheet.md#parse) leser ett stilark;
[`read(*paths)`](../../reference/navkit/stylesheet.md#read) og
[`load(pairs)`](../../reference/navkit/stylesheet.md#load) fletter flere i rekkefølge. Variablene fra alle flettes
først, og de senere vinner, så et tema er et stilark med variabeldefinisjoner som lastes etter reglene.

```python
from navkit.stylesheet import read

app.stylesheet = read("app.nss", "themes/dark.nss")  # reactive: the next frame repaints in the new colours
```

En widget kan ta med sitt eget stilark i [`stylesheet`](../../reference/navkit/widget.md#widgetstylesheet), som da
styrer den og undertreet dens i stedet for programmets.

Navigators regler er `navigator/styles/navigator.nss` (med `attributes.nss`); hvert tema i `navigator/styles/themes/`
definerer variablene. `load_scheme(theme)` i `navigator/lib/appearance/scheme.py` importerer widgetene og leser dem i
rekkefølge:

```python
from navigator.lib.appearance.scheme import load_scheme

app.stylesheet = load_scheme("nord")
```

`--theme NAME` velger et tema ved oppstart, og `--list-themes` navngir dem; brukerens paletter fra
*Alternativer > Farger* og lagrede temaer ligger ved siden av `navigator.ini`.
