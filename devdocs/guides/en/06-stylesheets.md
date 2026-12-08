# Stylesheets

Colours are never written in code. A widget paints with `self.style` or `self.part_style(...)`, and a `.nss`
stylesheet says what those are. The language is CSS in shape: selectors, braces, a cascade by specificity.

## A sheet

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

Declarations are [`Style`](../../reference/navkit/style.md#style)'s fields -- `fg`, `bg`, `bold`, `dim`, `italic`,
`underline`, `reverse`, `strike` -- or a property a widget declares (below). Values are literals:

| Kind | Spelling |
|---|---|
| named colour | `black` ... `light_gray`, `dark_gray` ... `white` (the sixteen VGA names) |
| palette index | `0` to `255` |
| true colour | `#0088ff`, `rgb(0, 136, 255)` |
| the terminal's own | `default` (on `fg` and `bg`) |
| flag | `true`, `false` |
| variable | `$name` |

An unknown property, an unreadable value or an undefined variable is an error naming the line.

## Selectors

| Selector | Matches |
|---|---|
| `Panel` | a widget whose class, or a base class, is named `Panel` |
| `.default` | a widget with that class in `classes` |
| `:focused` | a widget whose attribute of that name is true (`focused`, `focus_within`, `hovered`, `inert`, or any reactive attribute of yours) |
| `:not(.hidden)` | the negation of a compound |
| `#clock` | a widget whose `name` is `clock` |
| `Panel::row` | a *part* the widget paints, not a widget |
| `Dialog Button`, `Dialog > Button` | descendant, child |

Specificity is CSS's: names, then classes and states, then types. A tie goes to the rule loaded later. There is no
`!important`.

`#name` matches the reactive [`Widget.name`](../../reference/navkit/widget.md#widgetname), not a markup `id`. A widget a
rule names needs `name: "clock"` in its markup.

## The cascade

A widget's [`style`](../../reference/navkit/widget.md#widgetstyle) is computed, in this order:

1. the parent's style (every `Style` field inherits),
2. the matching rules,
3. the widget's own [`inline_style`](../../reference/navkit/widget.md#widgetinline_style).

A widget the sheet says nothing about looks like its container. `style` cannot be assigned; restyle a single
widget through its inline style, or by tagging it with a class:

```python
widget.merge_style("bg: red")        # overlays one property, keeps the rest
widget.inline_style = "fg: white; bold: true"  # replaces the inline style
widget.add_class("warning")          # matches .warning rules
widget.remove_class("warning")
```

Only reactive attributes restyle: a `:state` reading a plain attribute matches once and never again.

## Parts

What a widget paints that is not a widget of its own -- a list's rows, a frame's title -- is a part. The widget
declares its parts and passes their states when it paints.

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

- `part_style(part, *, classes=(), **states)` takes the part's classes and states; only truthy states count.
- A part inherits from the widget's own style; a widget's own state or class may narrow a part:
  `Panel:active::row`, `EditWindow.modified::title`.
- A part name the widget does not list in `parts` raises at the first paint.
- Resolve a part once per row or frame, not per cell.

## Style properties

A setting that is not a colour -- a border, a set of characters -- is a
[`StyleProperty`](../../reference/navkit/stylesheet.md#styleproperty) declared on the widget that reads it. The default
gives the type; `values` limits a keyword to a vocabulary. These do not inherit.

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

Reading a style property gives the cascade's answer; assigning one raises. A sheet naming a property no imported
widget declares is refused, so **a sheet is parsed after the widgets it styles are imported**.
`Widget.border` (`single`, `double`, ...) and `Widget.caret` (the cursor's shape) are declared on every widget.

## In markup

A component's `style:` block is its inline style, in the sheet's own value grammar, variables included:

```nml
from navkit.widget import Widget

StatusLine(Widget):
    name: "status"
    style:
        fg: black
        bg: $accent
```

## Loading sheets and themes

[`parse(text)`](../../reference/navkit/stylesheet.md#parse) reads one sheet;
[`read(*paths)`](../../reference/navkit/stylesheet.md#read) and [`load(pairs)`](../../reference/navkit/stylesheet.md#load)
merge several in order. Variables from all of them are merged first, later ones winning, so a theme is a sheet of
variable definitions loaded after the rules.

```python
from navkit.stylesheet import read

app.stylesheet = read("app.nss", "themes/dark.nss")  # reactive: the next frame repaints in the new colours
```

A widget may bring its own sheet in [`stylesheet`](../../reference/navkit/widget.md#widgetstylesheet), which then
governs it and its subtree instead of the application's.

Navigator's rules are `navigator/styles/navigator.nss` (with `attributes.nss`); each theme in
`navigator/styles/themes/` defines the variables. `load_scheme(theme)` in `navigator/lib/appearance/scheme.py`
imports the widgets and reads them in order:

```python
from navigator.lib.appearance.scheme import load_scheme

app.stylesheet = load_scheme("nord")
```

`--theme NAME` picks one at the start and `--list-themes` names them; the user's Options > Colors palettes and
stored themes live beside `navigator.ini`.
