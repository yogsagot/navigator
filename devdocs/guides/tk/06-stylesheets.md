<!-- source: 315cf2589486 -->
# Stil tablisalary

Reňkler hiç haçan kodda ýazylmaýar. Widjet `self.style` ýa-da `self.part_style(...)` bilen çyzýar, olaryň näme
bolýandygyny bolsa `.nss` stil tablisasy aýdýar. Dil görnüşi boýunça CSS: selektorlar, figuraly ýaýlar, anyklyk
boýunça kaskad.

## Tablisa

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

Yglan edişler [`Style`](../../reference/navkit/style.md#style)-yň meýdançalarydyr -- `fg`, `bg`, `bold`, `dim`,
`italic`, `underline`, `reverse`, `strike` -- ýa-da widjetiň yglan edýän häsiýeti (aşakda). Bahalar literallardyr:

| Görnüş | Ýazylyşy |
|---|---|
| atly reňk | `black` ... `light_gray`, `dark_gray` ... `white` (VGA-nyň on alty ady) |
| palitra indeksi | `0`-dan `255`-e çenli |
| hakyky reňk (true colour) | `#0088ff`, `rgb(0, 136, 255)` |
| terminalyň öz reňki | `default` (`fg` we `bg` üçin) |
| baýdak | `true`, `false` |
| üýtgeýän ululyk | `$name` |

Näbelli häsiýet, okap bolmaýan baha ýa-da kesgitlenmedik üýtgeýän ululyk setiri görkezýän ýalňyşlykdyr.

## Selektorlar

| Selektor | Gabat gelýär |
|---|---|
| `Panel` | klasy ýa-da esasy klasy `Panel` atly widjet |
| `.default` | `classes`-da şol klas bolan widjet |
| `:focused` | şol atly atributy hakyky (true) bolan widjet (`focused`, `focus_within`, `hovered`, `inert` ýa-da siziň islendik reaktiw atributyňyz) |
| `:not(.hidden)` | birleşmäniň inkäri |
| `#clock` | `name`-i `clock` bolan widjet |
| `Panel::row` | widjetiň çyzýan *bölegi*, widjet däl |
| `Dialog Button`, `Dialog > Button` | nesil, çaga |

Anyklyk CSS-däki ýalydyr: ilki atlar, soň klaslar we ýagdaýlar, soň görnüşler. Deňlikde soňra ýüklenen düzgün üstün
çykýar. `!important` ýok.

`#name` belgilemedäki `id`-ä däl-de, reaktiw [`Widget.name`](../../reference/navkit/widget.md#widgetname)-e gabat
gelýär. Düzgüniň atlandyrýan widjetine belgilemesinde `name: "clock"` gerek.

## Kaskad

Widjetiň [`style`](../../reference/navkit/widget.md#widgetstyle)-y hasaplanýan baha bolup, şu tertipde düzülýär:

1. ene widjetiň stili (her `Style` meýdançasy miras alynýar),
2. gabat gelýän düzgünler,
3. widjetiň öz [`inline_style`](../../reference/navkit/widget.md#widgetinline_style)-y.

Tablisanyň hiç zat aýtmaýan widjeti öz konteýneri ýaly görünýär. `style`-a baha berip bolmaýar; ýeke widjetiň stilini
onuň içerki stili arkaly ýa-da oňa klas dakmak bilen üýtgediň:

```python
widget.merge_style("bg: red")        # overlays one property, keeps the rest
widget.inline_style = "fg: white; bold: true"  # replaces the inline style
widget.add_class("warning")          # matches .warning rules
widget.remove_class("warning")
```

Diňe reaktiw atributlar stili üýtgedýär: adaty atributy okaýan `:state` bir gezek gabat gelýär we başga hiç haçan.

## Bölekler

Widjetiň çyzýan, ýöne özbaşdak widjet bolmadyk zady -- sanawyň setirleri, çarçuwanyň sözbaşysy -- bölekdir. Widjet öz
böleklerini yglan edýär we çyzanda olaryň ýagdaýlaryny berýär.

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

- `part_style(part, *, classes=(), **states)` bölegiň klaslaryny we ýagdaýlaryny alýar; diňe hakyky ýagdaýlar hasaba
  alynýar.
- Bölek widjetiň öz stilinden miras alýar; widjetiň öz ýagdaýy ýa-da klasy bölegi daraldyp biler:
  `Panel:active::row`, `EditWindow.modified::title`.
- Widjetiň `parts`-da görkezmeýän bölek ady ilkinji çyzylyşda kadadan çykma döredýär.
- Bölegi her öýjük üçin däl-de, her setir ýa-da kadr üçin bir gezek çözüň.

## Stil häsiýetleri

Reňk bolmadyk sazlama -- serhet, nyşanlar toplumy -- ony okaýan widjetde yglan edilen
[`StyleProperty`](../../reference/navkit/stylesheet.md#styleproperty)-dir. Deslapky baha görnüşi kesgitleýär; `values`
açar sözi belli bir sözlük bilen çäklendirýär. Bular miras alynmaýar.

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

Stil häsiýetini okamak kaskadyň jogabyny berýär; oňa baha bermek kadadan çykma döredýär. Hiç bir import edilen
widjetiň yglan etmeýän häsiýetini atlandyrýan tablisa ret edilýär, şonuň üçin **tablisa özüniň stillendirýän
widjetleri import edilenden soň okalýar**. `Widget.border` (`single`, `double`, ...) we `Widget.caret` (kursoryň
şekili) her widjetde yglan edilen.

## Belgilemede

Komponentiň `style:` bloky onuň içerki stilidir, tablisanyň öz baha grammatikasynda, üýtgeýän ululyklar hem şol sanda:

```nml
from navkit.widget import Widget

StatusLine(Widget):
    name: "status"
    style:
        fg: black
        bg: $accent
```

## Tablisalary we temalary ýüklemek

[`parse(text)`](../../reference/navkit/stylesheet.md#parse) bir tablisany okaýar;
[`read(*paths)`](../../reference/navkit/stylesheet.md#read) we
[`load(pairs)`](../../reference/navkit/stylesheet.md#load) birnäçesini tertip boýunça birleşdirýär. Olaryň hemmesiniň
üýtgeýän ululyklary ilki birleşdirilýär, soňkulary üstün çykýar, şonuň üçin tema düzgünlerden soň ýüklenýän üýtgeýän
ululyklaryň kesgitlemeleriniň tablisasydyr.

```python
from navkit.stylesheet import read

app.stylesheet = read("app.nss", "themes/dark.nss")  # reactive: the next frame repaints in the new colours
```

Widjet öz tablisasyny [`stylesheet`](../../reference/navkit/widget.md#widgetstylesheet)-de getirip biler, şonda ol
programmanyňky däl-de, şol widjeti we onuň kiçi agajyny dolandyrýar.

Navigator-yň düzgünleri `navigator/styles/navigator.nss` (`attributes.nss` bilen); `navigator/styles/themes/` içindäki
her tema üýtgeýän ululyklary kesgitleýär. `navigator/lib/appearance/scheme.py` içindäki `load_scheme(theme)`
widjetleri import edýär we olary tertip boýunça okaýar:

```python
from navigator.lib.appearance.scheme import load_scheme

app.stylesheet = load_scheme("nord")
```

`--theme NAME` başlanda birini saýlaýar, `--list-themes` bolsa olary sanaýar; ulanyjynyň *Parametrler > Reňkler*
palitralary we saklanan temalary `navigator.ini`-niň ýanynda ýaşaýar.
