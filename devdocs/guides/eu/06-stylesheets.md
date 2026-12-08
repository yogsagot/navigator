<!-- source: 315cf2589486 -->
# Estilo-orriak

Koloreak ez dira inoiz kodean idazten. Widget batek `self.style` edo `self.part_style(...)` erabiliz margotzen du, eta
`.nss` estilo-orri batek esaten du zer diren horiek. Lengoaiak CSS-ren itxura du: hautatzaileak, giltzak eta
espezifikotasunaren araberako kaskada.

## Orri bat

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

Deklarazioak [`Style`](../../reference/navkit/style.md#style) klasearen eremuak dira -- `fg`, `bg`, `bold`, `dim`,
`italic`, `underline`, `reverse`, `strike` -- edo widget batek deklaratzen duen propietate bat (ikus behean). Balioak
literalak dira:

| Mota | Idazkera |
|---|---|
| kolore izenduna | `black` ... `light_gray`, `dark_gray` ... `white` (hamasei VGA izenak) |
| paletako indizea | `0` eta `255` artean |
| kolore osoa (true colour) | `#0088ff`, `rgb(0, 136, 255)` |
| terminalaren berea | `default` (`fg` eta `bg` propietateetan) |
| bandera | `true`, `false` |
| aldagaia | `$name` |

Propietate ezezaguna, irakur ezin den balioa edo definitu gabeko aldagaia errore bat da, lerroa aipatzen duena.

## Hautatzaileak

| Hautatzailea | Zerekin egiten du bat |
|---|---|
| `Panel` | klasea, edo oinarrizko klase bat, `Panel` izenekoa duen widget batekin |
| `.default` | `classes` atributuan klase hori duen widget batekin |
| `:focused` | izen horretako atributua egiazkoa duen widget batekin (`focused`, `focus_within`, `hovered`, `inert`, edo zure edozein atributu erreaktibo) |
| `:not(.hidden)` | konposatu baten ukapenarekin |
| `#clock` | `name` atributua `clock` duen widget batekin |
| `Panel::row` | widgetak margotzen duen *zati* batekin, ez widget batekin |
| `Dialog Button`, `Dialog > Button` | ondorengoarekin, haurrarekin |

Espezifikotasuna CSS-rena da: izenak, gero klaseak eta egoerak, gero motak. Berdinketan, geroago kargatutako arauak
irabazten du. Ez dago `!important` aukerarik.

`#name` hautatzaileak [`Widget.name`](../../reference/navkit/widget.md#widgetname) erreaktiboarekin egiten du bat, ez
markaketako `id` batekin. Arau batek izendatzen duen widget batek `name: "clock"` behar du bere markaketan.

## Kaskada

Widget baten [`style`](../../reference/navkit/widget.md#widgetstyle) estiloa kalkulatu egiten da, ordena honetan:

1. gurasoaren estiloa (`Style` eremu guztiak heredatzen dira),
2. bat datozen arauak,
3. widgetaren beraren [`inline_style`](../../reference/navkit/widget.md#widgetinline_style).

Orriak ezer esaten ez dion widget batek bere edukiontziaren itxura du. `style` ezin da esleitu; widget bakar baten
estiloa aldatzeko, erabili haren lerroko estiloa (inline style), edo eman klase bat:

```python
widget.merge_style("bg: red")        # overlays one property, keeps the rest
widget.inline_style = "fg: white; bold: true"  # replaces the inline style
widget.add_class("warning")          # matches .warning rules
widget.remove_class("warning")
```

Atributu erreaktiboek bakarrik aldatzen dute estiloa: atributu arrunt bat irakurtzen duen `:state` batek behin egiten
du bat, eta inoiz ez berriro.

## Zatiak

Widget batek margotzen duen eta berezko widgeta ez den hori -- zerrenda baten errenkadak, marko baten izenburua --
zati bat da. Widgetak bere zatiak deklaratzen ditu, eta haien egoerak pasatzen ditu margotzean.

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

- `part_style(part, *, classes=(), **states)` metodoak zatiaren klaseak eta egoerak hartzen ditu; egoera egiazkoak
  bakarrik kontatzen dira.
- Zati batek widgetaren beraren estilotik heredatzen du; widgetaren beraren egoera edo klase batek zati bat murriztu
  dezake: `Panel:active::row`, `EditWindow.modified::title`.
- Widgetak `parts` atributuan zerrendatzen ez duen zati-izen batek salbuespena jaurtitzen du lehen margotzean.
- Ebatzi zati bat errenkada edo fotograma bakoitzeko behin, ez gelaxka bakoitzeko.

## Estilo-propietateak

Kolore bat ez den ezarpen bat -- ertz bat, karaktere multzo bat -- hura irakurtzen duen widgetean deklaratutako
[`StyleProperty`](../../reference/navkit/stylesheet.md#styleproperty) bat da. Balio lehenetsiak ematen du mota;
`values` argumentuak gako-hitz bat hiztegi jakin batera mugatzen du. Hauek ez dira heredatzen.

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

Estilo-propietate bat irakurtzeak kaskadaren erantzuna ematen du; bat esleitzeak salbuespena jaurtitzen du.
Inportatutako ezein widgetek deklaratzen ez duen propietatea aipatzen duen orria baztertu egiten da; beraz, **orri
bat estiloa ematen dien widgetak inportatu ondoren analizatzen da**. `Widget.border` (`single`, `double`, ...) eta
`Widget.caret` (kurtsorearen forma) widget guztietan daude deklaratuta.

## Markaketan

Osagai baten `style:` blokea haren lerroko estiloa da, orriaren beraren balio-gramatikan, aldagaiak barne:

```nml
from navkit.widget import Widget

StatusLine(Widget):
    name: "status"
    style:
        fg: black
        bg: $accent
```

## Orriak eta gaiak kargatzea

[`parse(text)`](../../reference/navkit/stylesheet.md#parse) funtzioak orri bat irakurtzen du;
[`read(*paths)`](../../reference/navkit/stylesheet.md#read) eta [`load(pairs)`](../../reference/navkit/stylesheet.md#load)
funtzioek hainbat batzen dituzte, ordenan. Guztien aldagaiak batzen dira lehenik, eta geroagokoek irabazten dute;
beraz, gai bat arauen ondoren kargatzen den aldagai-definizioen orri bat da.

```python
from navkit.stylesheet import read

app.stylesheet = read("app.nss", "themes/dark.nss")  # reactive: the next frame repaints in the new colours
```

Widget batek bere orria ekar dezake [`stylesheet`](../../reference/navkit/widget.md#widgetstylesheet) atributuan, eta
orduan orri horrek gobernatzen ditu widget hori eta haren azpizuhaitza, aplikazioarenaren ordez.

Navigator-en arauak `navigator/styles/navigator.nss` fitxategian daude (`attributes.nss` fitxategiarekin batera);
`navigator/styles/themes/` karpetako gai bakoitzak aldagaiak definitzen ditu. `navigator/lib/appearance/scheme.py`
moduluko `load_scheme(theme)` funtzioak widgetak inportatzen ditu eta orriak ordenan irakurtzen ditu:

```python
from navigator.lib.appearance.scheme import load_scheme

app.stylesheet = load_scheme("nord")
```

`--theme NAME` aukerak gai bat hautatzen du abiaraztean, eta `--list-themes` aukerak haien izenak ematen ditu;
erabiltzailearen *Aukerak > Koloreak* paletak eta gordetako gaiak `navigator.ini` fitxategiaren ondoan daude.
