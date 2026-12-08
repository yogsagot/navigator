<!-- source: 315cf2589486 -->
# Šablony stylů

Barvy se nikdy nepíší do kódu. Widget vykresluje pomocí `self.style` nebo `self.part_style(...)` a šablona stylů
`.nss` říká, co to je. Jazyk má tvar CSS: selektory, složené závorky, kaskáda podle specifičnosti.

## Šablona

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

Deklarace jsou pole třídy [`Style`](../../reference/navkit/style.md#style) -- `fg`, `bg`, `bold`, `dim`, `italic`,
`underline`, `reverse`, `strike` -- nebo vlastnost, kterou deklaruje widget (viz níže). Hodnoty jsou literály:

| Druh | Zápis |
|---|---|
| pojmenovaná barva | `black` ... `light_gray`, `dark_gray` ... `white` (šestnáct jmen VGA) |
| index palety | `0` až `255` |
| true color | `#0088ff`, `rgb(0, 136, 255)` |
| vlastní barva terminálu | `default` (u `fg` a `bg`) |
| příznak | `true`, `false` |
| proměnná | `$name` |

Neznámá vlastnost, nečitelná hodnota nebo nedefinovaná proměnná je chyba, která uvádí řádek.

## Selektory

| Selektor | Odpovídá |
|---|---|
| `Panel` | widgetu, jehož třída nebo základní třída se jmenuje `Panel` |
| `.default` | widgetu s touto třídou v `classes` |
| `:focused` | widgetu, jehož atribut tohoto jména je pravdivý (`focused`, `focus_within`, `hovered`, `inert` nebo kterýkoli váš reaktivní atribut) |
| `:not(.hidden)` | negaci složeného selektoru |
| `#clock` | widgetu, jehož `name` je `clock` |
| `Panel::row` | *části*, kterou widget vykresluje, nikoli widgetu |
| `Dialog Button`, `Dialog > Button` | potomkovi, přímému potomkovi |

Specifičnost je jako v CSS: jména, pak třídy a stavy, pak typy. Při shodě vyhrává pravidlo načtené později.
`!important` neexistuje.

`#name` odpovídá reaktivní vlastnosti [`Widget.name`](../../reference/navkit/widget.md#widgetname), nikoli `id` ze
značkování. Widget, který pravidlo jmenuje, potřebuje ve značkování `name: "clock"`.

## Kaskáda

Vlastnost [`style`](../../reference/navkit/widget.md#widgetstyle) widgetu je vypočítaná, v tomto pořadí:

1. styl rodiče (každé pole `Style` se dědí),
2. odpovídající pravidla,
3. vlastní [`inline_style`](../../reference/navkit/widget.md#widgetinline_style) widgetu.

Widget, o kterém šablona nic neříká, vypadá jako jeho kontejner. `style` nelze přiřadit; jednotlivý widget přestylujte
jeho inline stylem nebo tím, že mu přidáte třídu:

```python
widget.merge_style("bg: red")        # overlays one property, keeps the rest
widget.inline_style = "fg: white; bold: true"  # replaces the inline style
widget.add_class("warning")          # matches .warning rules
widget.remove_class("warning")
```

Styl mění jen reaktivní atributy: `:state`, který čte obyčejný atribut, se vyhodnotí jednou a pak už nikdy.

## Části

To, co widget vykresluje a co není samostatným widgetem -- řádky seznamu, titulek rámu --, je část. Widget své části
deklaruje a při vykreslování jim předává jejich stavy.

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

- `part_style(part, *, classes=(), **states)` přijímá třídy a stavy části; počítají se jen pravdivé stavy.
- Část dědí z vlastního stylu widgetu; stav nebo třída samotného widgetu může část zúžit: `Panel:active::row`,
  `EditWindow.modified::title`.
- Jméno části, které widget neuvádí v `parts`, vyvolá výjimku při prvním vykreslení.
- Část vyhodnocujte jednou na řádek nebo snímek, ne pro každou buňku.

## Vlastnosti stylu

Nastavení, které není barvou -- okraj, sada znaků --, je
[`StyleProperty`](../../reference/navkit/stylesheet.md#styleproperty) deklarovaná na widgetu, který ji čte. Výchozí
hodnota určuje typ; `values` omezuje klíčové slovo na daný slovník. Tyto vlastnosti se nedědí.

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

Čtení vlastnosti stylu vrací odpověď kaskády; přiřazení do ní vyvolá výjimku. Šablona, která jmenuje vlastnost, již
žádný importovaný widget nedeklaruje, je odmítnuta, takže **šablona se parsuje až po importu widgetů, které
styluje**. `Widget.border` (`single`, `double`, ...) a `Widget.caret` (tvar kurzoru) jsou deklarovány na každém
widgetu.

## Ve značkování

Blok `style:` komponenty je její inline styl, zapsaný vlastní gramatikou hodnot šablony, včetně proměnných:

```nml
from navkit.widget import Widget

StatusLine(Widget):
    name: "status"
    style:
        fg: black
        bg: $accent
```

## Načítání šablon a motivů

[`parse(text)`](../../reference/navkit/stylesheet.md#parse) přečte jednu šablonu;
[`read(*paths)`](../../reference/navkit/stylesheet.md#read) a [`load(pairs)`](../../reference/navkit/stylesheet.md#load)
jich sloučí několik v daném pořadí. Nejprve se sloučí proměnné ze všech, pozdější vyhrávají, takže motiv je šablona
s definicemi proměnných načtená po pravidlech.

```python
from navkit.stylesheet import read

app.stylesheet = read("app.nss", "themes/dark.nss")  # reactive: the next frame repaints in the new colours
```

Widget může přinést vlastní šablonu ve vlastnosti [`stylesheet`](../../reference/navkit/widget.md#widgetstylesheet),
která pak místo šablony aplikace řídí jej i jeho podstrom.

Pravidla Navigatoru jsou v `navigator/styles/navigator.nss` (s `attributes.nss`); každý motiv v
`navigator/styles/themes/` definuje proměnné. `load_scheme(theme)` v `navigator/lib/appearance/scheme.py` importuje
widgety a přečte je v pořadí:

```python
from navigator.lib.appearance.scheme import load_scheme

app.stylesheet = load_scheme("nord")
```

`--theme NAME` vybere motiv při spuštění a `--list-themes` je vypíše; uživatelovy palety z Volby > Barvy a uložené
motivy jsou vedle `navigator.ini`.
