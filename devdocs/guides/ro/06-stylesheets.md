<!-- source: 315cf2589486 -->
# Foi de stil

Culorile nu se scriu niciodată în cod. Un widget desenează cu `self.style` sau `self.part_style(...)`, iar o foaie de
stil `.nss` spune ce sunt acestea. Limbajul are forma CSS: selectori, acolade, o cascadă după specificitate.

## O foaie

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

Declarațiile sunt câmpurile lui [`Style`](../../reference/navkit/style.md#style) -- `fg`, `bg`, `bold`, `dim`,
`italic`, `underline`, `reverse`, `strike` -- sau o proprietate pe care o declară un widget (mai jos). Valorile sunt
literali:

| Tip | Scriere |
|---|---|
| culoare cu nume | `black` ... `light_gray`, `dark_gray` ... `white` (cele șaisprezece nume VGA) |
| index în paletă | de la `0` la `255` |
| culoare reală (true colour) | `#0088ff`, `rgb(0, 136, 255)` |
| culoarea terminalului însuși | `default` (pe `fg` și `bg`) |
| indicator | `true`, `false` |
| variabilă | `$name` |

O proprietate necunoscută, o valoare ilizibilă sau o variabilă nedefinită este o eroare care numește linia.

## Selectori

| Selector | Corespunde |
|---|---|
| `Panel` | unui widget a cărui clasă, sau o clasă de bază, se numește `Panel` |
| `.default` | unui widget care are acea clasă în `classes` |
| `:focused` | unui widget al cărui atribut cu acel nume este adevărat (`focused`, `focus_within`, `hovered`, `inert` sau orice atribut reactiv al dumneavoastră) |
| `:not(.hidden)` | negației unui selector compus |
| `#clock` | unui widget al cărui `name` este `clock` |
| `Panel::row` | unei *părți* pe care o desenează widgetul, nu unui widget |
| `Dialog Button`, `Dialog > Button` | unui descendent, unui copil |

Specificitatea este cea din CSS: nume, apoi clase și stări, apoi tipuri. La egalitate câștigă regula încărcată mai
târziu. Nu există `!important`.

`#name` corespunde proprietății reactive [`Widget.name`](../../reference/navkit/widget.md#widgetname), nu unui `id`
din marcaj. Un widget pe care îl numește o regulă are nevoie de `name: "clock"` în marcajul său.

## Cascada

[`style`](../../reference/navkit/widget.md#widgetstyle) al unui widget este calculat, în această ordine:

1. stilul părintelui (fiecare câmp al lui `Style` se moștenește),
2. regulile care corespund,
3. propriul [`inline_style`](../../reference/navkit/widget.md#widgetinline_style) al widgetului.

Un widget despre care foaia nu spune nimic arată ca containerul său. `style` nu poate fi atribuit; restilizați un
singur widget prin stilul său inline sau marcându-l cu o clasă:

```python
widget.merge_style("bg: red")        # overlays one property, keeps the rest
widget.inline_style = "fg: white; bold: true"  # replaces the inline style
widget.add_class("warning")          # matches .warning rules
widget.remove_class("warning")
```

Doar atributele reactive restilizează: o `:state` care citește un atribut obișnuit corespunde o dată și apoi
niciodată.

## Părți

Ceea ce desenează un widget și nu este un widget separat -- rândurile unei liste, titlul unui chenar -- este o parte.
Widgetul își declară părțile și le transmite stările atunci când desenează.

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

- `part_style(part, *, classes=(), **states)` primește clasele și stările părții; contează doar stările adevărate.
- O parte moștenește din stilul propriu al widgetului; o stare sau o clasă a widgetului poate restrânge o parte:
  `Panel:active::row`, `EditWindow.modified::title`.
- Un nume de parte pe care widgetul nu îl enumeră în `parts` ridică o excepție la prima desenare.
- Rezolvați o parte o dată pe rând sau pe cadru, nu pe fiecare celulă.

## Proprietăți de stil

O setare care nu este o culoare -- un chenar, un set de caractere -- este o
[`StyleProperty`](../../reference/navkit/stylesheet.md#styleproperty) declarată pe widgetul care o citește. Valoarea
implicită dă tipul; `values` limitează un cuvânt-cheie la un vocabular. Acestea nu se moștenesc.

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

Citirea unei proprietăți de stil dă răspunsul cascadei; atribuirea uneia ridică o excepție. O foaie care numește o
proprietate pe care niciun widget importat nu o declară este refuzată, așa că **o foaie este parsată după ce sunt
importate widgeturile pe care le stilizează**. `Widget.border` (`single`, `double`, ...) și `Widget.caret` (forma
cursorului) sunt declarate pe fiecare widget.

## În marcaj

Blocul `style:` al unei componente este stilul ei inline, în gramatica de valori a foii însăși, inclusiv variabilele:

```nml
from navkit.widget import Widget

StatusLine(Widget):
    name: "status"
    style:
        fg: black
        bg: $accent
```

## Încărcarea foilor și a temelor

[`parse(text)`](../../reference/navkit/stylesheet.md#parse) citește o foaie;
[`read(*paths)`](../../reference/navkit/stylesheet.md#read) și [`load(pairs)`](../../reference/navkit/stylesheet.md#load)
îmbină mai multe, în ordine. Variabilele din toate sunt îmbinate întâi, cele de mai târziu câștigând, așa că o temă
este o foaie de definiții de variabile încărcată după reguli.

```python
from navkit.stylesheet import read

app.stylesheet = read("app.nss", "themes/dark.nss")  # reactive: the next frame repaints in the new colours
```

Un widget își poate aduce propria foaie în [`stylesheet`](../../reference/navkit/widget.md#widgetstylesheet), care îl
guvernează apoi pe el și subarborele lui în locul celei a aplicației.

Regulile lui Navigator sunt `navigator/styles/navigator.nss` (cu `attributes.nss`); fiecare temă din
`navigator/styles/themes/` definește variabilele. `load_scheme(theme)` din `navigator/lib/appearance/scheme.py`
importă widgeturile și le citește în ordine:

```python
from navigator.lib.appearance.scheme import load_scheme

app.stylesheet = load_scheme("nord")
```

`--theme NAME` alege una la pornire, iar `--list-themes` le numește; paletele utilizatorului din *Opțiuni > Culori* și
temele salvate se află lângă `navigator.ini`.
