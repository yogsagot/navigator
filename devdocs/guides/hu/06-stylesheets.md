<!-- source: 315cf2589486 -->
# Stíluslapok

Színek soha nem szerepelnek a kódban. Egy widget a `self.style` vagy a `self.part_style(...)` értékkel rajzol, és egy
`.nss` stíluslap mondja meg, mik ezek. A nyelv formáját tekintve CSS: szelektorok, kapcsos zárójelek, specifitás
szerinti kaszkád.

## Egy stíluslap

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

A deklarációk a [`Style`](../../reference/navkit/style.md#style) mezői -- `fg`, `bg`, `bold`, `dim`, `italic`,
`underline`, `reverse`, `strike` --, vagy egy olyan tulajdonság, amelyet egy widget deklarál (lásd lent). Az értékek
literálok:

| Fajta | Írásmód |
|---|---|
| névvel megadott szín | `black` ... `light_gray`, `dark_gray` ... `white` (a tizenhat VGA-név) |
| palettaindex | `0`-tól `255`-ig |
| valódi szín (true colour) | `#0088ff`, `rgb(0, 136, 255)` |
| a terminál saját színe | `default` (az `fg` és a `bg` esetén) |
| jelző | `true`, `false` |
| változó | `$name` |

Az ismeretlen tulajdonság, az értelmezhetetlen érték vagy a nem definiált változó hiba, amely megnevezi a sort.

## Szelektorok

| Szelektor | Mire illeszkedik |
|---|---|
| `Panel` | olyan widgetre, amelynek osztálya vagy valamelyik alaposztálya `Panel` nevű |
| `.default` | olyan widgetre, amelynek `classes` attribútumában szerepel ez az osztály |
| `:focused` | olyan widgetre, amelynek ilyen nevű attribútuma igaz (`focused`, `focus_within`, `hovered`, `inert` vagy bármely saját reaktív attribútum) |
| `:not(.hidden)` | egy összetett szelektor tagadása |
| `#clock` | olyan widgetre, amelynek `name` értéke `clock` |
| `Panel::row` | egy *részre*, amelyet a widget rajzol, nem egy widgetre |
| `Dialog Button`, `Dialog > Button` | leszármazottra, gyermekre |

A specifitás a CSS-é: előbb a nevek, aztán az osztályok és állapotok, végül a típusok. Egyezésnél a később betöltött
szabály nyer. `!important` nincs.

A `#name` a reaktív [`Widget.name`](../../reference/navkit/widget.md#widgetname) tulajdonságra illeszkedik, nem a
jelölés `id` értékére. Az a widget, amelyet egy szabály megnevez, a jelölésében `name: "clock"` sort igényel.

## A kaszkád

Egy widget [`style`](../../reference/navkit/widget.md#widgetstyle) értéke számított érték, ebben a sorrendben áll
össze:

1. a szülő stílusa (minden `Style` mező öröklődik),
2. az illeszkedő szabályok,
3. a widget saját [`inline_style`](../../reference/navkit/widget.md#widgetinline_style) értéke.

Az a widget, amelyről a stíluslap semmit sem mond, úgy néz ki, mint a tárolója. A `style` nem kaphat értéket; egyetlen
widget stílusát a beágyazott stílusán keresztül, vagy egy osztály hozzáadásával módosíthatja:

```python
widget.merge_style("bg: red")        # overlays one property, keeps the rest
widget.inline_style = "fg: white; bold: true"  # replaces the inline style
widget.add_class("warning")          # matches .warning rules
widget.remove_class("warning")
```

Csak a reaktív attribútumok változtatják a stílust: egy sima attribútumot olvasó `:state` egyszer illeszkedik, és
aztán soha többé.

## Részek

Amit egy widget rajzol, de nem önálló widget -- egy lista sorai, egy keret címe --, az rész. A widget deklarálja a
részeit, és rajzoláskor átadja az állapotukat.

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

- A `part_style(part, *, classes=(), **states)` a rész osztályait és állapotait kapja meg; csak az igaz értékű
  állapotok számítanak.
- A rész a widget saját stílusából öröklődik; a widget saját állapota vagy osztálya szűkítheti a részt:
  `Panel:active::row`, `EditWindow.modified::title`.
- Ha egy részt a widget nem sorol fel a `parts` attribútumában, az első rajzoláskor kivételt dob.
- Egy részt soronként vagy képkockánként egyszer oldjon fel, ne cellánként.

## Stílustulajdonságok

Az a beállítás, amely nem szín -- egy szegély, egy karakterkészlet --, egy
[`StyleProperty`](../../reference/navkit/stylesheet.md#styleproperty), amelyet az a widget deklarál, amely olvassa. Az
alapérték adja meg a típust; a `values` egy kulcsszót adott szókészletre korlátoz. Ezek nem öröklődnek.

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

Egy stílustulajdonság olvasása a kaszkád válaszát adja; értékadás rá kivételt dob. A rendszer elutasítja azt a
stíluslapot, amely olyan tulajdonságot nevez meg, amelyet egyetlen importált widget sem deklarál, ezért **a
stíluslapot azután kell értelmezni, hogy az általa stílusozott widgeteket importálta**. A `Widget.border` (`single`,
`double`, ...) és a `Widget.caret` (a kurzor alakja) minden widgeten deklarálva van.

## Jelölésben

Egy komponens `style:` blokkja a beágyazott stílusa, a stíluslap saját értéknyelvtanával, a változókat is beleértve:

```nml
from navkit.widget import Widget

StatusLine(Widget):
    name: "status"
    style:
        fg: black
        bg: $accent
```

## Stíluslapok és témák betöltése

A [`parse(text)`](../../reference/navkit/stylesheet.md#parse) egy stíluslapot olvas be; a
[`read(*paths)`](../../reference/navkit/stylesheet.md#read) és a [`load(pairs)`](../../reference/navkit/stylesheet.md#load)
többet egyesít sorrendben. Előbb mindegyikük változói egyesülnek, a későbbiek nyernek, így a téma nem más, mint
változódefiníciók stíluslapja, amelyet a szabályok után tölt be a rendszer.

```python
from navkit.stylesheet import read

app.stylesheet = read("app.nss", "themes/dark.nss")  # reactive: the next frame repaints in the new colours
```

Egy widget hozhat saját stíluslapot a [`stylesheet`](../../reference/navkit/widget.md#widgetstylesheet)
tulajdonságában, amely ekkor az alkalmazásé helyett őt és a részfáját irányítja.

A Navigator szabályai a `navigator/styles/navigator.nss` fájlban vannak (az `attributes.nss` fájllal együtt); a
`navigator/styles/themes/` minden témája a változókat definiálja. A `navigator/lib/appearance/scheme.py` modul
`load_scheme(theme)` függvénye importálja a widgeteket, és sorrendben beolvassa őket:

```python
from navigator.lib.appearance.scheme import load_scheme

app.stylesheet = load_scheme("nord")
```

A `--theme NAME` az induláskor választ egyet, a `--list-themes` felsorolja őket; a felhasználó *Beállítások > Színek*
palettái és tárolt témái a `navigator.ini` mellett vannak.
