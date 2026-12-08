<!-- source: 315cf2589486 -->
# Tyylitiedostot

Värejä ei koskaan kirjoiteta koodiin. Widget piirtää arvoilla `self.style` tai `self.part_style(...)`, ja
`.nss`-tyylitiedosto kertoo, mitä ne ovat. Kieli on muodoltaan CSS:ää: valitsimet, aaltosulkeet ja spesifisyyteen
perustuva kaskadi.

## Tyylitiedosto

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

Määritykset ovat luokan [`Style`](../../reference/navkit/style.md#style) kenttiä -- `fg`, `bg`, `bold`, `dim`,
`italic`, `underline`, `reverse`, `strike` -- tai ominaisuus, jonka widget esittelee (alla). Arvot ovat literaaleja:

| Laji | Kirjoitusasu |
|---|---|
| nimetty väri | `black` ... `light_gray`, `dark_gray` ... `white` (kuusitoista VGA-nimeä) |
| paletin indeksi | `0`–`255` |
| tosiväri | `#0088ff`, `rgb(0, 136, 255)` |
| päätteen oma | `default` (kentissä `fg` ja `bg`) |
| lippu | `true`, `false` |
| muuttuja | `$name` |

Tuntematon ominaisuus, lukukelvoton arvo tai määrittelemätön muuttuja on virhe, joka nimeää rivin.

## Valitsimet

| Valitsin | Vastaa |
|---|---|
| `Panel` | widgetiä, jonka luokan tai kantaluokan nimi on `Panel` |
| `.default` | widgetiä, jonka `classes`-luettelossa on tämä luokka |
| `:focused` | widgetiä, jonka tämänniminen attribuutti on tosi (`focused`, `focus_within`, `hovered`, `inert` tai mikä tahansa oma reaktiivinen attribuuttisi) |
| `:not(.hidden)` | yhdistelmävalitsimen negaatiota |
| `#clock` | widgetiä, jonka `name` on `clock` |
| `Panel::row` | widgetin piirtämää *osaa*, ei widgetiä |
| `Dialog Button`, `Dialog > Button` | jälkeläistä, lasta |

Spesifisyys on sama kuin CSS:ssä: ensin nimet, sitten luokat ja tilat, sitten tyypit. Tasapelissä voittaa myöhemmin
ladattu sääntö. `!important`-määritystä ei ole.

`#name` vastaa reaktiivista ominaisuutta [`Widget.name`](../../reference/navkit/widget.md#widgetname), ei merkinnän
`id`:tä. Widget, jonka sääntö nimeää, tarvitsee merkinnässään rivin `name: "clock"`.

## Kaskadi

Widgetin [`style`](../../reference/navkit/widget.md#widgetstyle) lasketaan tässä järjestyksessä:

1. vanhemman tyyli (jokainen `Style`-kenttä periytyy),
2. vastaavat säännöt,
3. widgetin oma [`inline_style`](../../reference/navkit/widget.md#widgetinline_style).

Widget, josta tyylitiedosto ei sano mitään, näyttää säiliöltään. Ominaisuuteen `style` ei voi sijoittaa arvoa; muuta
yksittäisen widgetin tyyliä sen rivinsisäisellä tyylillä tai merkitsemällä se luokalla:

```python
widget.merge_style("bg: red")        # overlays one property, keeps the rest
widget.inline_style = "fg: white; bold: true"  # replaces the inline style
widget.add_class("warning")          # matches .warning rules
widget.remove_class("warning")
```

Vain reaktiiviset attribuutit muuttavat tyyliä: tavallista attribuuttia lukeva `:state` vastaa kerran eikä enää
koskaan.

## Osat

Se, minkä widget piirtää ja mikä ei ole oma widgetinsä -- luettelon rivit, kehyksen otsikko -- on osa. Widget
esittelee osansa ja välittää niiden tilat piirtäessään.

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

- `part_style(part, *, classes=(), **states)` ottaa osan luokat ja tilat; vain todeksi arvioituvat tilat lasketaan.
- Osa periytyy widgetin omasta tyylistä; widgetin oma tila tai luokka voi rajata osaa:
  `Panel:active::row`, `EditWindow.modified::title`.
- Osan nimi, jota widget ei luettele `parts`-määrityksessä, aiheuttaa poikkeuksen ensimmäisellä piirtokerralla.
- Ratkaise osan tyyli kerran riviä tai ruutua kohden, ei merkkisolua kohden.

## Tyyliominaisuudet

Asetus, joka ei ole väri -- reunus, merkkijoukko -- on
[`StyleProperty`](../../reference/navkit/stylesheet.md#styleproperty), joka esitellään sen lukevassa widgetissä.
Oletusarvo määrää tyypin; `values` rajaa avainsanan sanastoon. Nämä eivät periydy.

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

Tyyliominaisuuden lukeminen antaa kaskadin vastauksen; arvon sijoittaminen siihen aiheuttaa poikkeuksen.
Tyylitiedosto, joka nimeää ominaisuuden, jota yksikään tuotu widget ei esittele, hylätään, joten **tyylitiedosto
jäsennetään vasta, kun sen tyylittämät widgetit on tuotu**. `Widget.border` (`single`, `double`, ...) ja
`Widget.caret` (kohdistimen muoto) on esitelty jokaisessa widgetissä.

## Merkinnässä

Komponentin `style:`-lohko on sen rivinsisäinen tyyli, tyylitiedoston omalla arvokieliopilla, muuttujat mukaan
lukien:

```nml
from navkit.widget import Widget

StatusLine(Widget):
    name: "status"
    style:
        fg: black
        bg: $accent
```

## Tyylitiedostojen ja teemojen lataaminen

[`parse(text)`](../../reference/navkit/stylesheet.md#parse) lukee yhden tyylitiedoston;
[`read(*paths)`](../../reference/navkit/stylesheet.md#read) ja [`load(pairs)`](../../reference/navkit/stylesheet.md#load)
yhdistävät useita järjestyksessä. Kaikkien muuttujat yhdistetään ensin, myöhemmät voittavat, joten teema on
muuttujamäärittelyjen tyylitiedosto, joka ladataan sääntöjen jälkeen.

```python
from navkit.stylesheet import read

app.stylesheet = read("app.nss", "themes/dark.nss")  # reactive: the next frame repaints in the new colours
```

Widget voi tuoda oman tyylitiedostonsa ominaisuudessa [`stylesheet`](../../reference/navkit/widget.md#widgetstylesheet),
jolloin se hallitsee widgetiä ja sen alipuuta sovelluksen tyylitiedoston sijaan.

Navigatorin säännöt ovat tiedostossa `navigator/styles/navigator.nss` (ja `attributes.nss`); jokainen hakemiston
`navigator/styles/themes/` teema määrittelee muuttujat. Tiedoston `navigator/lib/appearance/scheme.py` funktio
`load_scheme(theme)` tuo widgetit ja lukee tiedostot järjestyksessä:

```python
from navigator.lib.appearance.scheme import load_scheme

app.stylesheet = load_scheme("nord")
```

`--theme NAME` valitsee teeman käynnistettäessä ja `--list-themes` luettelee teemat; käyttäjän paletit
(*Valinnat > Värit*) ja tallennetut teemat ovat tiedoston `navigator.ini` vieressä.
