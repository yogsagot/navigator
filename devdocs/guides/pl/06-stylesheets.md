<!-- source: 315cf2589486 -->
# Arkusze stylów

Kolorów nigdy nie zapisuje się w kodzie. Widżet rysuje za pomocą `self.style` lub `self.part_style(...)`, a arkusz
stylów `.nss` mówi, czym one są. Język ma kształt CSS: selektory, nawiasy klamrowe, kaskada według specyficzności.

## Arkusz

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

Deklaracje to pola [`Style`](../../reference/navkit/style.md#style) -- `fg`, `bg`, `bold`, `dim`, `italic`,
`underline`, `reverse`, `strike` -- albo właściwość, którą deklaruje widżet (niżej). Wartości są literałami:

| Rodzaj | Zapis |
|---|---|
| nazwany kolor | `black` ... `light_gray`, `dark_gray` ... `white` (szesnaście nazw VGA) |
| indeks palety | od `0` do `255` |
| true colour | `#0088ff`, `rgb(0, 136, 255)` |
| kolor samego terminala | `default` (w `fg` i `bg`) |
| flaga | `true`, `false` |
| zmienna | `$name` |

Nieznana właściwość, nieczytelna wartość lub niezdefiniowana zmienna to błąd, który podaje wiersz.

## Selektory

| Selektor | Pasuje do |
|---|---|
| `Panel` | widżetu, którego klasa lub klasa bazowa nazywa się `Panel` |
| `.default` | widżetu z tą klasą w `classes` |
| `:focused` | widżetu, którego atrybut o tej nazwie jest prawdziwy (`focused`, `focus_within`, `hovered`, `inert` lub dowolny własny atrybut reaktywny) |
| `:not(.hidden)` | negacji selektora złożonego |
| `#clock` | widżetu, którego `name` to `clock` |
| `Panel::row` | *części*, którą widżet rysuje, a nie widżetu |
| `Dialog Button`, `Dialog > Button` | potomka, dziecka |

Specyficzność jest taka jak w CSS: najpierw nazwy, potem klasy i stany, potem typy. Przy remisie wygrywa reguła
wczytana później. Nie ma `!important`.

`#name` pasuje do reaktywnego [`Widget.name`](../../reference/navkit/widget.md#widgetname), a nie do `id` ze
znaczników. Widżet, który reguła nazywa, potrzebuje w znacznikach `name: "clock"`.

## Kaskada

[`style`](../../reference/navkit/widget.md#widgetstyle) widżetu jest wartością obliczaną, w tej kolejności:

1. styl rodzica (każde pole `Style` jest dziedziczone),
2. pasujące reguły,
3. własny [`inline_style`](../../reference/navkit/widget.md#widgetinline_style) widżetu.

Widżet, o którym arkusz nic nie mówi, wygląda jak jego kontener. Do `style` nie można przypisać wartości; pojedynczy
widżet zmienia się przez jego styl inline albo przez nadanie mu klasy:

```python
widget.merge_style("bg: red")        # overlays one property, keeps the rest
widget.inline_style = "fg: white; bold: true"  # replaces the inline style
widget.add_class("warning")          # matches .warning rules
widget.remove_class("warning")
```

Styl zmieniają tylko atrybuty reaktywne: `:state` czytający zwykły atrybut dopasuje się raz i nigdy więcej.

## Części

To, co widżet rysuje, a co nie jest osobnym widżetem -- wiersze listy, tytuł ramki -- jest częścią. Widżet deklaruje
swoje części i przy rysowaniu przekazuje ich stany.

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

- `part_style(part, *, classes=(), **states)` przyjmuje klasy i stany części; liczą się tylko stany prawdziwe.
- Część dziedziczy po własnym stylu widżetu; własny stan lub klasa widżetu może zawęzić część:
  `Panel:active::row`, `EditWindow.modified::title`.
- Nazwa części, której widżet nie wymienia w `parts`, zgłasza wyjątek przy pierwszym rysowaniu.
- Część należy rozwiązywać raz na wiersz lub klatkę, a nie dla każdej komórki.

## Właściwości stylu

Ustawienie, które nie jest kolorem -- obramowanie, zestaw znaków -- to
[`StyleProperty`](../../reference/navkit/stylesheet.md#styleproperty) zadeklarowana w widżecie, który ją czyta.
Wartość domyślna wyznacza typ; `values` ogranicza słowo kluczowe do słownika. Te właściwości nie są dziedziczone.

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

Odczyt właściwości stylu daje odpowiedź kaskady; przypisanie zgłasza wyjątek. Arkusz, który nazywa właściwość
niezadeklarowaną przez żaden zaimportowany widżet, jest odrzucany, więc **arkusz parsuje się po zaimportowaniu
widżetów, które styluje**. `Widget.border` (`single`, `double`, ...) i `Widget.caret` (kształt kursora) są
zadeklarowane w każdym widżecie.

## W znacznikach

Blok `style:` komponentu to jego styl inline, w gramatyce wartości samego arkusza, łącznie ze zmiennymi:

```nml
from navkit.widget import Widget

StatusLine(Widget):
    name: "status"
    style:
        fg: black
        bg: $accent
```

## Wczytywanie arkuszy i motywów

[`parse(text)`](../../reference/navkit/stylesheet.md#parse) czyta jeden arkusz;
[`read(*paths)`](../../reference/navkit/stylesheet.md#read) i [`load(pairs)`](../../reference/navkit/stylesheet.md#load)
łączą kilka po kolei. Najpierw łączone są zmienne ze wszystkich, przy czym wygrywają późniejsze, więc motyw to arkusz
definicji zmiennych wczytany po regułach.

```python
from navkit.stylesheet import read

app.stylesheet = read("app.nss", "themes/dark.nss")  # reactive: the next frame repaints in the new colours
```

Widżet może przynieść własny arkusz w [`stylesheet`](../../reference/navkit/widget.md#widgetstylesheet), który wtedy
rządzi nim i jego poddrzewem zamiast arkusza aplikacji.

Reguły Navigatora to `navigator/styles/navigator.nss` (wraz z `attributes.nss`); każdy motyw w
`navigator/styles/themes/` definiuje zmienne. `load_scheme(theme)` w `navigator/lib/appearance/scheme.py` importuje
widżety i czyta je po kolei:

```python
from navigator.lib.appearance.scheme import load_scheme

app.stylesheet = load_scheme("nord")
```

`--theme NAME` wybiera motyw przy uruchomieniu, a `--list-themes` wymienia motywy; palety użytkownika z
*Opcje > Kolory* i zapisane motywy leżą obok `navigator.ini`.
