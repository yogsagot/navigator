<!-- source: 315cf2589486 -->
# Stila lapas

Krāsas nekad netiek rakstītas kodā. Logrīks zīmē ar `self.style` vai `self.part_style(...)`, un `.nss` stila lapa
nosaka, kas tie ir. Valoda pēc formas ir CSS: selektori, figūriekavas, kaskāde pēc specifiskuma.

## Stila lapa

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

Deklarācijas ir [`Style`](../../reference/navkit/style.md#style) lauki -- `fg`, `bg`, `bold`, `dim`, `italic`,
`underline`, `reverse`, `strike` -- vai īpašība, ko deklarē logrīks (skatiet tālāk). Vērtības ir literāļi:

| Veids | Pieraksts |
|---|---|
| nosaukta krāsa | `black` ... `light_gray`, `dark_gray` ... `white` (sešpadsmit VGA nosaukumi) |
| paletes indekss | no `0` līdz `255` |
| patiesā krāsa (true colour) | `#0088ff`, `rgb(0, 136, 255)` |
| paša termināļa | `default` (laukos `fg` un `bg`) |
| karogs | `true`, `false` |
| mainīgais | `$name` |

Nezināma īpašība, nenolasāma vērtība vai nedefinēts mainīgais ir kļūda, kas nosauc rindu.

## Selektori

| Selektors | Atbilst |
|---|---|
| `Panel` | logrīkam, kura klasi vai bāzes klasi sauc `Panel` |
| `.default` | logrīkam, kura `classes` ir šī klase |
| `:focused` | logrīkam, kura tāda paša nosaukuma atribūts ir patiess (`focused`, `focus_within`, `hovered`, `inert` vai jebkurš jūsu reaktīvais atribūts) |
| `:not(.hidden)` | salikta selektora noliegumam |
| `#clock` | logrīkam, kura `name` ir `clock` |
| `Panel::row` | *daļai*, ko logrīks zīmē, nevis logrīkam |
| `Dialog Button`, `Dialog > Button` | pēcnācējam, bērnam |

Specifiskums ir tāds pats kā CSS: nosaukumi, tad klases un stāvokļi, tad tipi. Neizšķirta gadījumā uzvar vēlāk
ielādētais noteikums. `!important` nav.

`#name` atbilst reaktīvajai īpašībai [`Widget.name`](../../reference/navkit/widget.md#widgetname), nevis iezīmēšanas
`id`. Logrīkam, ko noteikums nosauc, iezīmēšanā vajag `name: "clock"`.

## Kaskāde

Logrīka [`style`](../../reference/navkit/widget.md#widgetstyle) ir aprēķināta vērtība, šādā secībā:

1. vecāka stils (katrs `Style` lauks tiek mantots),
2. atbilstošie noteikumi,
3. paša logrīka [`inline_style`](../../reference/navkit/widget.md#widgetinline_style).

Logrīks, par kuru stila lapa neko nesaka, izskatās kā tā konteiners. `style` nevar piešķirt; atsevišķa logrīka stilu
mainiet ar tā iekļauto stilu vai, piešķirot tam klasi:

```python
widget.merge_style("bg: red")        # overlays one property, keeps the rest
widget.inline_style = "fg: white; bold: true"  # replaces the inline style
widget.add_class("warning")          # matches .warning rules
widget.remove_class("warning")
```

Stilu maina tikai reaktīvi atribūti: `:state`, kas nolasa parastu atribūtu, atbilst vienreiz un nekad vairs.

## Daļas

Tas, ko logrīks zīmē, bet kas nav atsevišķs logrīks -- saraksta rindas, rāmja virsraksts --, ir daļa. Logrīks
deklarē savas daļas un, zīmējot, nodod to stāvokļus.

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

- `part_style(part, *, classes=(), **states)` saņem daļas klases un stāvokļus; ņemti vērā tiek tikai patiesi
  stāvokļi.
- Daļa manto no paša logrīka stila; logrīka paša stāvoklis vai klase var daļu sašaurināt: `Panel:active::row`,
  `EditWindow.modified::title`.
- Daļas nosaukums, ko logrīks nav ierakstījis `parts`, izraisa izņēmumu pirmajā zīmēšanā.
- Izrēķiniet daļas stilu vienreiz rindai vai kadram, nevis katrai šūnai.

## Stila īpašības

Iestatījums, kas nav krāsa -- apmale, rakstzīmju kopa --, ir
[`StyleProperty`](../../reference/navkit/stylesheet.md#styleproperty), kas deklarēta logrīkā, kurš to nolasa.
Noklusējuma vērtība nosaka tipu; `values` ierobežo atslēgvārdu ar vārdu krājumu. Tās netiek mantotas.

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

Stila īpašības nolasīšana dod kaskādes atbildi; piešķiršana izraisa izņēmumu. Stila lapu, kas nosauc īpašību, ko
nedeklarē neviens importēts logrīks, noraida, tāpēc **stila lapu parsē pēc tam, kad ir importēti logrīki, kuriem tā
nosaka stilu**. `Widget.border` (`single`, `double`, ...) un `Widget.caret` (kursora forma) ir deklarētas katrā
logrīkā.

## Iezīmēšanā

Komponenta `style:` bloks ir tā iekļautais stils, pierakstīts ar pašas stila lapas vērtību gramatiku, ieskaitot
mainīgos:

```nml
from navkit.widget import Widget

StatusLine(Widget):
    name: "status"
    style:
        fg: black
        bg: $accent
```

## Stila lapu un tēmu ielāde

[`parse(text)`](../../reference/navkit/stylesheet.md#parse) nolasa vienu stila lapu;
[`read(*paths)`](../../reference/navkit/stylesheet.md#read) un [`load(pairs)`](../../reference/navkit/stylesheet.md#load)
apvieno vairākas pēc kārtas. Vispirms tiek apvienoti visu lapu mainīgie, un uzvar vēlākie, tāpēc tēma ir mainīgo
definīciju stila lapa, ko ielādē pēc noteikumiem.

```python
from navkit.stylesheet import read

app.stylesheet = read("app.nss", "themes/dark.nss")  # reactive: the next frame repaints in the new colours
```

Logrīks var nest savu stila lapu īpašībā [`stylesheet`](../../reference/navkit/widget.md#widgetstylesheet), un tad
tā lietotnes stila lapas vietā nosaka stilu šim logrīkam un tā apakškokam.

Navigator noteikumi ir `navigator/styles/navigator.nss` (kopā ar `attributes.nss`); katra tēma direktorijā
`navigator/styles/themes/` definē mainīgos. `load_scheme(theme)` failā `navigator/lib/appearance/scheme.py`
importē logrīkus un nolasa tās pēc kārtas:

```python
from navigator.lib.appearance.scheme import load_scheme

app.stylesheet = load_scheme("nord")
```

`--theme NAME` izvēlas tēmu startējot, un `--list-themes` tās uzskaita; lietotāja paletes no *Iestatījumi > Krāsas*
un saglabātās tēmas glabājas blakus `navigator.ini`.
