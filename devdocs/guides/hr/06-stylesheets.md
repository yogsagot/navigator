<!-- source: 315cf2589486 -->
# Stilske tablice

Boje se nikad ne pišu u kodu. Widget iscrtava sa `self.style` ili `self.part_style(...)`, a stilska tablica `.nss`
(stylesheet) određuje što su oni. Jezik je oblikom CSS: selektori, vitičaste zagrade, kaskada po specifičnosti.

## Tablica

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

Deklaracije su polja klase [`Style`](../../reference/navkit/style.md#style) -- `fg`, `bg`, `bold`, `dim`, `italic`,
`underline`, `reverse`, `strike` -- ili svojstvo koje widget deklarira (vidi niže). Vrijednosti su literali:

| Vrsta | Zapis |
|---|---|
| imenovana boja | `black` ... `light_gray`, `dark_gray` ... `white` (šesnaest VGA imena) |
| indeks palete | `0` do `255` |
| prava boja (true colour) | `#0088ff`, `rgb(0, 136, 255)` |
| boja samog terminala | `default` (na `fg` i `bg`) |
| zastavica | `true`, `false` |
| varijabla | `$name` |

Nepoznato svojstvo, nečitljiva vrijednost ili nedefinirana varijabla pogreška je koja navodi redak.

## Selektori

| Selektor | Odgovara |
|---|---|
| `Panel` | widgetu čija se klasa, ili osnovna klasa, zove `Panel` |
| `.default` | widgetu koji tu klasu ima u `classes` |
| `:focused` | widgetu čiji je atribut toga imena istinit (`focused`, `focus_within`, `hovered`, `inert` ili bilo koji vaš reaktivni atribut) |
| `:not(.hidden)` | negaciji složenog selektora |
| `#clock` | widgetu čiji je `name` jednak `clock` |
| `Panel::row` | *dijelu* koji widget iscrtava, a ne widgetu |
| `Dialog Button`, `Dialog > Button` | potomku, djetetu |

Specifičnost je ona iz CSS-a: imena, zatim klase i stanja, zatim tipovi. Pri izjednačenju pobjeđuje kasnije učitano
pravilo. `!important` ne postoji.

`#name` odgovara reaktivnom [`Widget.name`](../../reference/navkit/widget.md#widgetname), a ne `id`-u iz
označavanja. Widget koji pravilo imenuje treba u svom označavanju `name: "clock"`.

## Kaskada

[`style`](../../reference/navkit/widget.md#widgetstyle) widgeta izračunava se ovim redom:

1. stil roditelja (svako polje klase `Style` nasljeđuje se),
2. pravila koja odgovaraju,
3. vlastiti [`inline_style`](../../reference/navkit/widget.md#widgetinline_style) widgeta.

Widget o kojem tablica ništa ne kaže izgleda kao njegov spremnik. `style` se ne može dodijeliti; pojedini widget
preoblikujte njegovim ugrađenim stilom (inline style) ili tako da mu dodate klasu:

```python
widget.merge_style("bg: red")        # overlays one property, keeps the rest
widget.inline_style = "fg: white; bold: true"  # replaces the inline style
widget.add_class("warning")          # matches .warning rules
widget.remove_class("warning")
```

Stil mijenjaju samo reaktivni atributi: `:state` koji čita običan atribut odgovori jednom i nikad više.

## Dijelovi

Ono što widget iscrtava, a nije zaseban widget -- reci popisa, naslov okvira -- jest dio. Widget deklarira svoje
dijelove i pri iscrtavanju predaje njihova stanja.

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

- `part_style(part, *, classes=(), **states)` prima klase i stanja dijela; računaju se samo istinita stanja.
- Dio nasljeđuje vlastiti stil widgeta; vlastito stanje ili klasa widgeta mogu suziti dio:
  `Panel:active::row`, `EditWindow.modified::title`.
- Ime dijela koje widget ne navodi u `parts` baca iznimku pri prvom iscrtavanju.
- Dio razriješite jednom po retku ili okviru, a ne po ćeliji.

## Stilska svojstva

Postavka koja nije boja -- obrub, skup znakova -- jest
[`StyleProperty`](../../reference/navkit/stylesheet.md#styleproperty) deklariran na widgetu koji je čita. Zadana
vrijednost određuje tip; `values` ograničava ključnu riječ na zadani rječnik. Ta se svojstva ne nasljeđuju.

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

Čitanje stilskog svojstva daje odgovor kaskade; dodjela baca iznimku. Tablica koja imenuje svojstvo što ga ne
deklarira nijedan uvezeni widget odbija se, pa se **tablica raščlanjuje tek nakon što su uvezeni widgeti koje
oblikuje**. `Widget.border` (`single`, `double`, ...) i `Widget.caret` (oblik pokazivača) deklarirani su na svakom
widgetu.

## U označavanju

Blok `style:` komponente njezin je ugrađeni stil, u gramatici vrijednosti same tablice, uključujući varijable:

```nml
from navkit.widget import Widget

StatusLine(Widget):
    name: "status"
    style:
        fg: black
        bg: $accent
```

## Učitavanje tablica i tema

[`parse(text)`](../../reference/navkit/stylesheet.md#parse) čita jednu tablicu;
[`read(*paths)`](../../reference/navkit/stylesheet.md#read) i [`load(pairs)`](../../reference/navkit/stylesheet.md#load)
spajaju nekoliko njih redom. Varijable iz svih njih spajaju se prve, a kasnije imaju prednost, pa je tema tablica
definicija varijabli učitana nakon pravila.

```python
from navkit.stylesheet import read

app.stylesheet = read("app.nss", "themes/dark.nss")  # reactive: the next frame repaints in the new colours
```

Widget može donijeti vlastitu tablicu u [`stylesheet`](../../reference/navkit/widget.md#widgetstylesheet), koja tada
upravlja njime i njegovim podstablom umjesto tablice aplikacije.

Navigatorova su pravila `navigator/styles/navigator.nss` (uz `attributes.nss`); svaka tema u
`navigator/styles/themes/` definira varijable. `load_scheme(theme)` u `navigator/lib/appearance/scheme.py` uvozi
widgete i čita ih redom:

```python
from navigator.lib.appearance.scheme import load_scheme

app.stylesheet = load_scheme("nord")
```

`--theme NAME` bira temu pri pokretanju, a `--list-themes` ih nabraja; korisnikove palete iz *Mogućnosti > Boje* i
spremljene teme nalaze se uz `navigator.ini`.
