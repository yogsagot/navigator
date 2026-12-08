<!-- source: 315cf2589486 -->
# Šablóny štýlov

Farby sa nikdy nepíšu do kódu. Widget kreslí pomocou `self.style` alebo `self.part_style(...)` a šablóna štýlov
`.nss` hovorí, čo to je. Jazyk má tvar CSS: selektory, zložené zátvorky, kaskáda podľa špecificity.

## Šablóna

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

Deklarácie sú polia triedy [`Style`](../../reference/navkit/style.md#style) -- `fg`, `bg`, `bold`, `dim`, `italic`,
`underline`, `reverse`, `strike` -- alebo vlastnosť, ktorú deklaruje widget (nižšie). Hodnoty sú literály:

| Druh | Zápis |
|---|---|
| pomenovaná farba | `black` ... `light_gray`, `dark_gray` ... `white` (šestnásť mien VGA) |
| index palety | `0` až `255` |
| plná farba (true colour) | `#0088ff`, `rgb(0, 136, 255)` |
| vlastná farba terminálu | `default` (pri `fg` a `bg`) |
| príznak | `true`, `false` |
| premenná | `$name` |

Neznáma vlastnosť, nečitateľná hodnota alebo nedefinovaná premenná je chyba s uvedením riadka.

## Selektory

| Selektor | Zodpovedá |
|---|---|
| `Panel` | widgetu, ktorého trieda alebo základná trieda sa volá `Panel` |
| `.default` | widgetu s touto triedou v `classes` |
| `:focused` | widgetu, ktorého atribút s týmto menom je pravdivý (`focused`, `focus_within`, `hovered`, `inert` alebo ktorýkoľvek váš reaktívny atribút) |
| `:not(.hidden)` | negácii zloženého selektora |
| `#clock` | widgetu, ktorého `name` je `clock` |
| `Panel::row` | *časti*, ktorú widget kreslí, nie widgetu |
| `Dialog Button`, `Dialog > Button` | potomkovi v ľubovoľnej hĺbke, priamemu potomkovi |

Špecificita je ako v CSS: mená, potom triedy a stavy, potom typy. Pri rovnosti vyhráva pravidlo načítané neskôr.
`!important` neexistuje.

`#name` zodpovedá reaktívnej vlastnosti [`Widget.name`](../../reference/navkit/widget.md#widgetname), nie `id`
zo značkovania. Widget, ktorý pravidlo menuje, potrebuje vo svojom značkovaní `name: "clock"`.

## Kaskáda

[`style`](../../reference/navkit/widget.md#widgetstyle) widgetu je vypočítaná hodnota, v tomto poradí:

1. štýl rodiča (každé pole `Style` sa dedí),
2. zodpovedajúce pravidlá,
3. vlastný [`inline_style`](../../reference/navkit/widget.md#widgetinline_style) widgetu.

Widget, o ktorom šablóna nič nehovorí, vyzerá ako jeho kontajner. `style` sa nedá priradiť; jednotlivý widget
preštylujte cez jeho inline štýl alebo tak, že ho označíte triedou:

```python
widget.merge_style("bg: red")        # overlays one property, keeps the rest
widget.inline_style = "fg: white; bold: true"  # replaces the inline style
widget.add_class("warning")          # matches .warning rules
widget.remove_class("warning")
```

Štýl menia len reaktívne atribúty: `:state`, ktorý číta obyčajný atribút, zodpovedá raz a potom už nikdy.

## Časti

To, čo widget kreslí a nie je samostatným widgetom -- riadky zoznamu, titulok rámu --, je časť. Widget deklaruje
svoje časti a pri kreslení im odovzdá ich stavy.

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

- `part_style(part, *, classes=(), **states)` berie triedy a stavy časti; počítajú sa len pravdivé stavy.
- Časť dedí z vlastného štýlu widgetu; vlastný stav alebo trieda widgetu môže časť zúžiť:
  `Panel:active::row`, `EditWindow.modified::title`.
- Meno časti, ktoré widget neuvádza v `parts`, vyvolá výnimku pri prvom kreslení.
- Časť vyhodnoťte raz na riadok alebo snímku, nie na každú bunku.

## Štýlové vlastnosti

Nastavenie, ktoré nie je farbou -- okraj, sada znakov --, je
[`StyleProperty`](../../reference/navkit/stylesheet.md#styleproperty) deklarovaná na widgete, ktorý ju číta.
Predvolená hodnota určuje typ; `values` obmedzuje kľúčové slovo na slovník. Tieto vlastnosti sa nededia.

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

Čítanie štýlovej vlastnosti vráti odpoveď kaskády; priradenie vyvolá výnimku. Šablóna, ktorá menuje vlastnosť,
ktorú nedeklaruje žiadny importovaný widget, sa odmietne, preto **sa šablóna parsuje až po importe widgetov, ktoré
štýluje**. `Widget.border` (`single`, `double`, ...) a `Widget.caret` (tvar kurzora) sú deklarované na každom
widgete.

## V značkovaní

Blok `style:` komponentu je jeho inline štýl, v gramatike hodnôt samotnej šablóny, vrátane premenných:

```nml
from navkit.widget import Widget

StatusLine(Widget):
    name: "status"
    style:
        fg: black
        bg: $accent
```

## Načítanie šablón a motívov

[`parse(text)`](../../reference/navkit/stylesheet.md#parse) prečíta jednu šablónu;
[`read(*paths)`](../../reference/navkit/stylesheet.md#read) a [`load(pairs)`](../../reference/navkit/stylesheet.md#load)
ich zlúčia viac v danom poradí. Premenné zo všetkých sa zlúčia najprv a neskoršie vyhrávajú, takže motív je šablóna
definícií premenných načítaná po pravidlách.

```python
from navkit.stylesheet import read

app.stylesheet = read("app.nss", "themes/dark.nss")  # reactive: the next frame repaints in the new colours
```

Widget si môže priniesť vlastnú šablónu v [`stylesheet`](../../reference/navkit/widget.md#widgetstylesheet), ktorá
potom riadi jeho a jeho podstrom namiesto šablóny aplikácie.

Pravidlá Navigatora sú v `navigator/styles/navigator.nss` (s `attributes.nss`); každý motív v
`navigator/styles/themes/` definuje premenné. `load_scheme(theme)` v `navigator/lib/appearance/scheme.py`
importuje widgety a prečíta ich v poradí:

```python
from navigator.lib.appearance.scheme import load_scheme

app.stylesheet = load_scheme("nord")
```

`--theme NAME` vyberie motív pri štarte a `--list-themes` ich vymenuje; používateľove palety z *Možnosti > Farby*
a uložené motívy sú vedľa `navigator.ini`.
