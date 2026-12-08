<!-- source: 315cf2589486 -->
# Stylesheets

Farben stehen nie im Code. Ein Widget zeichnet mit `self.style` oder `self.part_style(...)`, und ein
`.nss`-Stylesheet legt fest, was diese sind. Die Sprache hat die Form von CSS: Selektoren, geschweifte Klammern, eine
Kaskade nach Spezifität.

## Ein Stylesheet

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

Deklarationen sind die Felder von [`Style`](../../reference/navkit/style.md#style) -- `fg`, `bg`, `bold`, `dim`,
`italic`, `underline`, `reverse`, `strike` -- oder eine Eigenschaft, die ein Widget deklariert (siehe unten). Werte
sind Literale:

| Art | Schreibweise |
|---|---|
| benannte Farbe | `black` ... `light_gray`, `dark_gray` ... `white` (die sechzehn VGA-Namen) |
| Palettenindex | `0` bis `255` |
| True Color | `#0088ff`, `rgb(0, 136, 255)` |
| die des Terminals | `default` (bei `fg` und `bg`) |
| Flag | `true`, `false` |
| Variable | `$name` |

Eine unbekannte Eigenschaft, ein unlesbarer Wert oder eine undefinierte Variable ist ein Fehler, der die Zeile nennt.

## Selektoren

| Selektor | Trifft zu auf |
|---|---|
| `Panel` | ein Widget, dessen Klasse oder eine Basisklasse `Panel` heißt |
| `.default` | ein Widget mit dieser Klasse in `classes` |
| `:focused` | ein Widget, dessen gleichnamiges Attribut wahr ist (`focused`, `focus_within`, `hovered`, `inert` oder ein beliebiges eigenes reaktives Attribut) |
| `:not(.hidden)` | die Negation eines zusammengesetzten Selektors |
| `#clock` | ein Widget, dessen `name` `clock` ist |
| `Panel::row` | einen *Teil*, den das Widget zeichnet, kein Widget |
| `Dialog Button`, `Dialog > Button` | Nachfahre, Kind |

Die Spezifität ist die von CSS: Namen, dann Klassen und Zustände, dann Typen. Bei Gleichstand gewinnt die später
geladene Regel. Es gibt kein `!important`.

`#name` trifft auf das reaktive [`Widget.name`](../../reference/navkit/widget.md#widgetname) zu, nicht auf eine
Markup-`id`. Ein Widget, das eine Regel nennt, braucht `name: "clock"` in seinem Markup.

## Die Kaskade

Der [`style`](../../reference/navkit/widget.md#widgetstyle) eines Widgets wird berechnet, in dieser Reihenfolge:

1. der Stil des Elternelements (jedes Feld von `Style` wird vererbt),
2. die passenden Regeln,
3. der eigene [`inline_style`](../../reference/navkit/widget.md#widgetinline_style) des Widgets.

Ein Widget, über das das Stylesheet nichts sagt, sieht aus wie sein Container. `style` lässt sich nicht zuweisen;
ändern Sie den Stil eines einzelnen Widgets über seinen Inline-Stil oder indem Sie ihm eine Klasse geben:

```python
widget.merge_style("bg: red")        # overlays one property, keeps the rest
widget.inline_style = "fg: white; bold: true"  # replaces the inline style
widget.add_class("warning")          # matches .warning rules
widget.remove_class("warning")
```

Nur reaktive Attribute lösen eine neue Stilberechnung aus: Ein `:state`, der ein gewöhnliches Attribut liest, trifft
einmal zu und danach nie wieder.

## Teile

Was ein Widget zeichnet, ohne dass es ein eigenes Widget ist -- die Zeilen einer Liste, der Titel eines Rahmens --,
ist ein Teil. Das Widget deklariert seine Teile und übergibt beim Zeichnen ihre Zustände.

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

- `part_style(part, *, classes=(), **states)` nimmt die Klassen und Zustände des Teils entgegen; nur wahre Zustände
  zählen.
- Ein Teil erbt vom eigenen Stil des Widgets; ein Zustand oder eine Klasse des Widgets selbst kann einen Teil
  eingrenzen: `Panel:active::row`, `EditWindow.modified::title`.
- Ein Teilname, den das Widget nicht in `parts` aufführt, löst beim ersten Zeichnen eine Ausnahme aus.
- Ermitteln Sie einen Teil einmal pro Zeile oder Frame, nicht pro Zelle.

## Stileigenschaften

Eine Einstellung, die keine Farbe ist -- ein Rahmen, ein Satz Zeichen --, ist eine
[`StyleProperty`](../../reference/navkit/stylesheet.md#styleproperty), deklariert an dem Widget, das sie liest. Der
Standardwert gibt den Typ vor; `values` beschränkt ein Schlüsselwort auf ein Vokabular. Diese Eigenschaften werden
nicht vererbt.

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

Das Lesen einer Stileigenschaft liefert die Antwort der Kaskade; eine Zuweisung löst eine Ausnahme aus. Ein
Stylesheet, das eine Eigenschaft nennt, die kein importiertes Widget deklariert, wird abgewiesen, daher **wird ein
Stylesheet erst geparst, nachdem die Widgets, die es gestaltet, importiert sind**.
`Widget.border` (`single`, `double`, ...) und `Widget.caret` (die Form des Cursors) sind an jedem Widget deklariert.

## Im Markup

Der `style:`-Block einer Komponente ist ihr Inline-Stil, in der Wertegrammatik des Stylesheets, Variablen
eingeschlossen:

```nml
from navkit.widget import Widget

StatusLine(Widget):
    name: "status"
    style:
        fg: black
        bg: $accent
```

## Stylesheets und Themes laden

[`parse(text)`](../../reference/navkit/stylesheet.md#parse) liest ein Stylesheet;
[`read(*paths)`](../../reference/navkit/stylesheet.md#read) und
[`load(pairs)`](../../reference/navkit/stylesheet.md#load) führen mehrere der Reihe nach zusammen. Die Variablen aus
allen werden zuerst zusammengeführt, wobei spätere gewinnen; ein Theme (Farbschema) ist also ein Stylesheet aus
Variablendefinitionen, das nach den Regeln geladen wird.

```python
from navkit.stylesheet import read

app.stylesheet = read("app.nss", "themes/dark.nss")  # reactive: the next frame repaints in the new colours
```

Ein Widget kann in [`stylesheet`](../../reference/navkit/widget.md#widgetstylesheet) sein eigenes Stylesheet
mitbringen, das dann statt dem der Anwendung für das Widget und seinen Teilbaum gilt.

Navigators Regeln stehen in `navigator/styles/navigator.nss` (mit `attributes.nss`); jedes Theme in
`navigator/styles/themes/` definiert die Variablen. `load_scheme(theme)` in `navigator/lib/appearance/scheme.py`
importiert die Widgets und liest sie der Reihe nach:

```python
from navigator.lib.appearance.scheme import load_scheme

app.stylesheet = load_scheme("nord")
```

`--theme NAME` wählt beim Start eines aus und `--list-themes` nennt sie; die Paletten des Benutzers aus
*Optionen > Farben* und gespeicherte Themes liegen neben `navigator.ini`.
