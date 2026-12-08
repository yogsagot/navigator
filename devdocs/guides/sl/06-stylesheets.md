<!-- source: 315cf2589486 -->
# Slogovne datoteke

Barve se nikoli ne pišejo v kodo. Gradnik riše s `self.style` ali `self.part_style(...)`, kaj to je, pa pove
slogovna datoteka `.nss`. Jezik ima obliko CSS: izbirniki, zavite oklepaje, kaskado po specifičnosti.

## Slogovna datoteka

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

Deklaracije so polja razreda [`Style`](../../reference/navkit/style.md#style) -- `fg`, `bg`, `bold`, `dim`,
`italic`, `underline`, `reverse`, `strike` -- ali lastnost, ki jo deklarira gradnik (spodaj). Vrednosti so literali:

| Vrsta | Zapis |
|---|---|
| poimenovana barva | `black` ... `light_gray`, `dark_gray` ... `white` (šestnajst imen VGA) |
| indeks palete | od `0` do `255` |
| prava barva (true colour) | `#0088ff`, `rgb(0, 136, 255)` |
| terminalova lastna | `default` (pri `fg` in `bg`) |
| zastavica | `true`, `false` |
| spremenljivka | `$name` |

Neznana lastnost, neberljiva vrednost ali nedefinirana spremenljivka je napaka, ki navede vrstico.

## Izbirniki

| Izbirnik | Ujema se z |
|---|---|
| `Panel` | gradnikom, katerega razred ali osnovni razred se imenuje `Panel` |
| `.default` | gradnikom, ki ima ta razred v `classes` |
| `:focused` | gradnikom, katerega atribut s tem imenom je resničen (`focused`, `focus_within`, `hovered`, `inert` ali kateri koli vaš reaktivni atribut) |
| `:not(.hidden)` | negacijo sestavljenega izbirnika |
| `#clock` | gradnikom, katerega `name` je `clock` |
| `Panel::row` | *delom*, ki ga gradnik izriše, ne gradnikom |
| `Dialog Button`, `Dialog > Button` | potomcem, otrokom |

Specifičnost je enaka kot v CSS: imena, nato razredi in stanja, nato tipi. Pri izenačenju zmaga pravilo, naloženo
pozneje. `!important` ne obstaja.

`#name` se ujema z reaktivnim [`Widget.name`](../../reference/navkit/widget.md#widgetname), ne z `id` v oznakah.
Gradnik, ki ga pravilo poimenuje, potrebuje v svojih oznakah `name: "clock"`.

## Kaskada

[`style`](../../reference/navkit/widget.md#widgetstyle) gradnika je izračunana vrednost, v tem vrstnem redu:

1. slog starša (vsako polje `Style` se deduje),
2. pravila, ki se ujemajo,
3. lasten [`inline_style`](../../reference/navkit/widget.md#widgetinline_style) gradnika.

Gradnik, o katerem slogovna datoteka ne pove ničesar, je videti kot njegov vsebnik. `style` ni mogoče prirediti;
posamezen gradnik preoblikujete z njegovim vrstičnim slogom ali tako, da mu dodate razred:

```python
widget.merge_style("bg: red")        # overlays one property, keeps the rest
widget.inline_style = "fg: white; bold: true"  # replaces the inline style
widget.add_class("warning")          # matches .warning rules
widget.remove_class("warning")
```

Slog spremenijo le reaktivni atributi: `:state`, ki bere navaden atribut, se ujema enkrat in nikoli več.

## Deli

Kar gradnik izriše, a ni samostojen gradnik -- vrstice seznama, naslov okvirja --, je del. Gradnik svoje dele
deklarira in pri risanju poda njihova stanja.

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

- `part_style(part, *, classes=(), **states)` sprejme razrede in stanja dela; štejejo le resnična stanja.
- Del deduje od lastnega sloga gradnika; lastno stanje ali razred gradnika lahko del zoži:
  `Panel:active::row`, `EditWindow.modified::title`.
- Ime dela, ki ga gradnik ne navede v `parts`, sproži izjemo ob prvem izrisu.
- Del razrešite enkrat na vrstico ali sličico, ne za vsako celico.

## Slogovne lastnosti

Nastavitev, ki ni barva -- obroba, nabor znakov --, je
[`StyleProperty`](../../reference/navkit/stylesheet.md#styleproperty), deklarirana na gradniku, ki jo bere. Privzeta
vrednost določa tip; `values` omeji ključno besedo na besednjak. Te lastnosti se ne dedujejo.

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

Branje slogovne lastnosti vrne odgovor kaskade; prirejanje sproži izjemo. Slogovna datoteka, ki poimenuje lastnost,
ki je ne deklarira noben uvožen gradnik, je zavrnjena, zato se **slogovna datoteka razčleni šele potem, ko so uvoženi
gradniki, ki jih oblikuje**. `Widget.border` (`single`, `double`, ...) in `Widget.caret` (oblika kazalca) sta
deklarirana na vsakem gradniku.

## V oznakah

Blok `style:` komponente je njen vrstični slog, v slovnici vrednosti same slogovne datoteke, vključno s
spremenljivkami:

```nml
from navkit.widget import Widget

StatusLine(Widget):
    name: "status"
    style:
        fg: black
        bg: $accent
```

## Nalaganje slogovnih datotek in tem

[`parse(text)`](../../reference/navkit/stylesheet.md#parse) prebere eno slogovno datoteko;
[`read(*paths)`](../../reference/navkit/stylesheet.md#read) in [`load(pairs)`](../../reference/navkit/stylesheet.md#load)
združita več slogovnih datotek po vrsti. Najprej se združijo spremenljivke iz vseh, poznejše zmagajo, zato je tema slogovna datoteka
z definicijami spremenljivk, naložena za pravili.

```python
from navkit.stylesheet import read

app.stylesheet = read("app.nss", "themes/dark.nss")  # reactive: the next frame repaints in the new colours
```

Gradnik lahko prinese lastno slogovno datoteko v [`stylesheet`](../../reference/navkit/widget.md#widgetstylesheet), ki
potem namesto aplikacijine ureja njega in njegovo poddrevo.

Navigatorjeva pravila so v `navigator/styles/navigator.nss` (z `attributes.nss`); vsaka tema v
`navigator/styles/themes/` definira spremenljivke. `load_scheme(theme)` v `navigator/lib/appearance/scheme.py` uvozi
gradnike in jih prebere po vrsti:

```python
from navigator.lib.appearance.scheme import load_scheme

app.stylesheet = load_scheme("nord")
```

`--theme NAME` izbere temo ob zagonu, `--list-themes` pa jih našteje; uporabnikove palete iz *Možnosti > Barve* in
shranjene teme so ob datoteki `navigator.ini`.
