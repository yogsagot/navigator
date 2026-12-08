<!-- source: 315cf2589486 -->
# Stiililehed

Värve ei kirjutata kunagi koodi. Vidin joonistab `self.style` või `self.part_style(...)` abil ja `.nss`-stiilileht
ütleb, mis need on. Keel on kujult CSS: selektorid, looksulud, kaskaad spetsiifilisuse järgi.

## Stiilileht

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

Deklaratsioonid on [`Style`](../../reference/navkit/style.md#style) väljad -- `fg`, `bg`, `bold`, `dim`, `italic`,
`underline`, `reverse`, `strike` -- või omadus, mille vidin deklareerib (vt allpool). Väärtused on literaalid:

| Liik | Kirjapilt |
|---|---|
| nimega värv | `black` ... `light_gray`, `dark_gray` ... `white` (kuusteist VGA nime) |
| paleti indeks | `0` kuni `255` |
| täisvärv | `#0088ff`, `rgb(0, 136, 255)` |
| terminali enda värv | `default` (omadustel `fg` ja `bg`) |
| lipp | `true`, `false` |
| muutuja | `$name` |

Tundmatu omadus, loetamatu väärtus või defineerimata muutuja on viga, mis nimetab rea.

## Selektorid

| Selektor | Sobib |
|---|---|
| `Panel` | vidinaga, mille klassi või baasklassi nimi on `Panel` |
| `.default` | vidinaga, mille `classes` sisaldab seda klassi |
| `:focused` | vidinaga, mille selle nimega atribuut on tõene (`focused`, `focus_within`, `hovered`, `inert` või mõni teie enda reaktiivne atribuut) |
| `:not(.hidden)` | liitselektori eitusega |
| `#clock` | vidinaga, mille `name` on `clock` |
| `Panel::row` | *osaga*, mida vidin joonistab, mitte vidinaga |
| `Dialog Button`, `Dialog > Button` | järglasega, otsese alamaga |

Spetsiifilisus on CSS-i oma: nimed, siis klassid ja olekud, siis tüübid. Viigi korral võidab hiljem laaditud reegel.
`!important` puudub.

`#name` sobib reaktiivse [`Widget.name`](../../reference/navkit/widget.md#widgetname) omadusega, mitte märgistuse
`id`-ga. Vidin, mida reegel nimetab, vajab oma märgistuses rida `name: "clock"`.

## Kaskaad

Vidina [`style`](../../reference/navkit/widget.md#widgetstyle) on arvutatud väärtus, mis koostatakse selles
järjekorras:

1. vanema stiil (iga `Style` väli pärandub),
2. sobivad reeglid,
3. vidina enda [`inline_style`](../../reference/navkit/widget.md#widgetinline_style).

Vidin, mille kohta stiilileht midagi ei ütle, näeb välja nagu selle konteiner. `style` ei saa omistada; üksiku vidina
stiili muutke selle reasisese stiili kaudu või märkige see klassiga:

```python
widget.merge_style("bg: red")        # overlays one property, keeps the rest
widget.inline_style = "fg: white; bold: true"  # replaces the inline style
widget.add_class("warning")          # matches .warning rules
widget.remove_class("warning")
```

Stiili muudavad ainult reaktiivsed atribuudid: `:state`, mis loeb tavalist atribuuti, sobib ühe korra ja mitte kunagi
enam.

## Osad

See, mida vidin joonistab ja mis pole omaette vidin -- loendi read, raami pealkiri --, on osa. Vidin deklareerib oma
osad ja annab joonistamisel kaasa nende olekud.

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

- `part_style(part, *, classes=(), **states)` võtab osa klassid ja olekud; arvesse lähevad ainult tõesed olekud.
- Osa pärib vidina enda stiili; vidina enda olek või klass võib osa kitsendada: `Panel:active::row`,
  `EditWindow.modified::title`.
- Osa nimi, mida vidin oma `parts` loendis ei nimeta, tõstatab erindi esimesel joonistamisel.
- Leidke osa stiil üks kord rea või kaadri kohta, mitte iga lahtri kohta.

## Stiiliomadused

Säte, mis pole värv -- ääris, märkide komplekt --, on
[`StyleProperty`](../../reference/navkit/stylesheet.md#styleproperty), mis deklareeritakse vidinal, kes seda loeb.
Vaikeväärtus annab tüübi; `values` piirab võtmesõna kindla sõnavaraga. Need ei pärandu.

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

Stiiliomaduse lugemine annab kaskaadi vastuse; selle omistamine tõstatab erindi. Stiilileht, mis nimetab omadust, mida
ükski imporditud vidin ei deklareeri, lükatakse tagasi, seega **stiilileht parsitakse pärast nende vidinate importimist,
mida see kujundab**. `Widget.border` (`single`, `double`, ...) ja `Widget.caret` (kursori kuju) on deklareeritud igal
vidinal.

## Märgistuses

Komponendi `style:` plokk on selle reasisene stiil, stiililehe enda väärtuste grammatikas, muutujad kaasa arvatud:

```nml
from navkit.widget import Widget

StatusLine(Widget):
    name: "status"
    style:
        fg: black
        bg: $accent
```

## Stiililehtede ja teemade laadimine

[`parse(text)`](../../reference/navkit/stylesheet.md#parse) loeb ühe stiililehe;
[`read(*paths)`](../../reference/navkit/stylesheet.md#read) ja [`load(pairs)`](../../reference/navkit/stylesheet.md#load)
liidavad mitu järjekorras. Kõigi nende muutujad liidetakse kõigepealt, hilisemad võidavad, nii et teema on
muutujamääratluste stiilileht, mis laaditakse pärast reegleid.

```python
from navkit.stylesheet import read

app.stylesheet = read("app.nss", "themes/dark.nss")  # reactive: the next frame repaints in the new colours
```

Vidin võib tuua kaasa oma stiililehe atribuudis [`stylesheet`](../../reference/navkit/widget.md#widgetstylesheet), mis
siis rakenduse oma asemel kehtib tema ja tema alampuu kohta.

Navigatori reeglid on failis `navigator/styles/navigator.nss` (koos failiga `attributes.nss`); iga teema kataloogis
`navigator/styles/themes/` defineerib muutujad. `load_scheme(theme)` moodulis `navigator/lib/appearance/scheme.py`
impordib vidinad ja loeb need järjekorras:

```python
from navigator.lib.appearance.scheme import load_scheme

app.stylesheet = load_scheme("nord")
```

`--theme NAME` valib teema käivitamisel ja `--list-themes` loetleb need; kasutaja *Valikud > Värvid* paletid ja
salvestatud teemad asuvad faili `navigator.ini` kõrval.
