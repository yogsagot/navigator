<!-- source: 315cf2589486 -->
# Stilu lopys

Kruosys nikod naroksta kodā. Lūgreiks zeimej ar `self.style` voi `self.part_style(...)`, a `.nss` stilu lopa pasoka,
kas tī ir. Volūdys forma ir CSS: selektori, figurīkovys, kaskade piec specifiskuma.

## Lopa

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

Deklaracejis ir [`Style`](../../reference/navkit/style.md#style) lauki -- `fg`, `bg`, `bold`, `dim`, `italic`,
`underline`, `reverse`, `strike` -- voi eipašeiba, kuru deklarej lūgreiks (zamuok). Vierteibys ir literali:

| Veids | Pīraksts |
|---|---|
| nūsaukta kruosa | `black` ... `light_gray`, `dark_gray` ... `white` (sešpadsmit VGA vuordi) |
| paletis indekss | `0` da `255` |
| eistuo kruosa | `#0088ff`, `rgb(0, 136, 255)` |
| terminala poša | `default` (pi `fg` i `bg`) |
| karūdzeņš | `true`, `false` |
| mainīgais | `$name` |

Nazynoma eipašeiba, nanūlasoma vierteiba voi nadefināts mainīgais ir klaida, kura nūsauc rindu.

## Selektori

| Selektors | Atbylst |
|---|---|
| `Panel` | lūgreikam, kura klase voi bazis klase saucās `Panel` |
| `.default` | lūgreikam, kuram `classes` ir itei klase |
| `:focused` | lūgreikam, kura tuo poša vuorda atributs ir patīss (`focused`, `focus_within`, `hovered`, `inert` voi jebkurs jiusu reaktivs atributs) |
| `:not(.hidden)` | salyktuo selektora nūlīgumam |
| `#clock` | lūgreikam, kura `name` ir `clock` |
| `Panel::row` | *daļai*, kuru zeimej lūgreiks, na lūgreikam |
| `Dialog Button`, `Dialog > Button` | pēcnuoceja, bārns |

Specifiskums ir kai CSS: vuordi, tod klasis i stuovūkli, tod tipi. Pi vīnaidu uzvar vāluok īluodeituo nūsacejuma.
`!important` nav.

`#name` atbylst reaktivajam [`Widget.name`](../../reference/navkit/widget.md#widgetname), na īzeimēšonys `id`.
Lūgreikam, kuru nūsauc nūsacejums, juo īzeimēšonā vajag `name: "clock"`.

## Kaskade

Lūgreika [`style`](../../reference/navkit/widget.md#widgetstyle) ir aprēķinuota vierteiba, itamā kuortā:

1. vacuoka stils (kotrs `Style` lauks manto),
2. atbyldūšī nūsacejumi,
3. lūgreika paša [`inline_style`](../../reference/navkit/widget.md#widgetinline_style).

Lūgreiks, par kuru lopa nikuo nasoka, izaver kai juo konteiners. `style` navar pīškiert; vīnam lūgreikam stilu
mainit ar juo inline stilu voi pīškirūt jam klasi:

```python
widget.merge_style("bg: red")        # overlays one property, keeps the rest
widget.inline_style = "fg: white; bold: true"  # replaces the inline style
widget.add_class("warning")          # matches .warning rules
widget.remove_class("warning")
```

Stilu maina tik reaktivi atributi: `:state`, kurs lasa parostu atributu, atbylst vīnu reizi i nikod vairs.

## Daļys

Tys, kū lūgreiks zeimej i kas nav pats sovs lūgreiks -- saroksta rindys, ramis vyrsroksts --, ir daļa. Lūgreiks
deklarej sovys daļys i, zeimejūt, padūd jūs stuovūkļus.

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

- `part_style(part, *, classes=(), **states)` jam daļys klasis i stuovūkļus; skaitās tik patīsi stuovūkli.
- Daļa manto nu lūgreika paša stila; lūgreika stuovūklis voi klase var daļu sašaurynuot:
  `Panel:active::row`, `EditWindow.modified::title`.
- Daļys vuords, kura lūgreiks nav nūsaucs `parts`, izraisa izjāmumu pi pyrmuos zeimēšonys.
- Daļu nūsokit vīnu reizi rindai voi kadram, na kotrai šunai.

## Stila eipašeibys

Īstatejums, kurs nav kruosa -- rame, simbolu kūps --, ir
[`StyleProperty`](../../reference/navkit/stylesheet.md#styleproperty), deklarāta tymā lūgreikā, kurs jū lasa.
Nūklusiejuma vierteiba nūsoka tipu; `values` ībežoj atslāgvuordu ar nūteiktu vuordu kūpu. Itūs namanto.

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

Stila eipašeibys nūlaseišona dūd kaskadis atbiļdi; pīškieršona izraisa izjāmumu. Lopu, kura nūsauc eipašeibu, kuru
nivīns importāts lūgreiks nadeklarej, atraida, tuoleļ **lopu parsej piec tam, kod importāti lūgreiki, kurus jei
stilizej**. `Widget.border` (`single`, `double`, ...) i `Widget.caret` (kursora forma) ir deklarāti kotram lūgreikam.

## Īzeimēšonā

Komponenta `style:` bloks ir juo inline stils, lopys pošys vierteibu gramatikā, ari ar mainīgajim:

```nml
from navkit.widget import Widget

StatusLine(Widget):
    name: "status"
    style:
        fg: black
        bg: $accent
```

## Lopu i temu īluode

[`parse(text)`](../../reference/navkit/stylesheet.md#parse) nūlasa vīnu lopu;
[`read(*paths)`](../../reference/navkit/stylesheet.md#read) i [`load(pairs)`](../../reference/navkit/stylesheet.md#load)
apvīnoj vairuokys piec kuortys. Vyspyrms apvīnoj vysu lopu mainīgūs, uzvar vāluokī, tuoleļ tema ir mainīgūs
definiciju lopa, īluodeita piec nūsacejumim.

```python
from navkit.stylesheet import read

app.stylesheet = read("app.nss", "themes/dark.nss")  # reactive: the next frame repaints in the new colours
```

Lūgreiks var atnest sovu lopu [`stylesheet`](../../reference/navkit/widget.md#widgetstylesheet); tod jei, na lītuotnis
lopa, puorvolda jū i juo apakškūku.

Navigatora nūsacejumi ir `navigator/styles/navigator.nss` (ar `attributes.nss`); kotra tema
`navigator/styles/themes/` definej mainīgūs. `load_scheme(theme)` failā `navigator/lib/appearance/scheme.py`
importej lūgreikus i nūlasa jūs piec kuortys:

```python
from navigator.lib.appearance.scheme import load_scheme

app.stylesheet = load_scheme("nord")
```

`--theme NAME` izavielej temu startā, `--list-themes` jis nūsauc; lītuotuoja paletis nu *Īstatejumi > Kruosys* i
saglobuotuos temys atsarūn tamā pošā direktorejā, kur `navigator.ini`.
