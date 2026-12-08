<!-- source: 315cf2589486 -->
# Fulls d'estils

Els colors no s'escriuen mai al codi. Un giny pinta amb `self.style` o `self.part_style(...)`, i un full d'estils
`.nss` diu què són. El llenguatge té la forma de CSS: selectors, claus i una cascada per especificitat.

## Un full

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

Les declaracions són els camps de [`Style`](../../reference/navkit/style.md#style) -- `fg`, `bg`, `bold`, `dim`,
`italic`, `underline`, `reverse`, `strike` -- o una propietat que declara un giny (vegeu més avall). Els valors són
literals:

| Tipus | Grafia |
|---|---|
| color amb nom | `black` ... `light_gray`, `dark_gray` ... `white` (els setze noms de la VGA) |
| índex de paleta | de `0` a `255` |
| color real | `#0088ff`, `rgb(0, 136, 255)` |
| el del mateix terminal | `default` (a `fg` i `bg`) |
| indicador | `true`, `false` |
| variable | `$name` |

Una propietat desconeguda, un valor illegible o una variable no definida és un error que indica la línia.

## Selectors

| Selector | Correspon a |
|---|---|
| `Panel` | un giny la classe del qual, o una classe base, es diu `Panel` |
| `.default` | un giny amb aquesta classe a `classes` |
| `:focused` | un giny l'atribut del qual amb aquest nom és cert (`focused`, `focus_within`, `hovered`, `inert` o qualsevol atribut reactiu vostre) |
| `:not(.hidden)` | la negació d'un compost |
| `#clock` | un giny el `name` del qual és `clock` |
| `Panel::row` | una *part* que pinta el giny, no un giny |
| `Dialog Button`, `Dialog > Button` | descendent, fill |

L'especificitat és la de CSS: noms, després classes i estats, després tipus. En cas d'empat guanya la regla carregada
més tard. No hi ha `!important`.

`#name` correspon al reactiu [`Widget.name`](../../reference/navkit/widget.md#widgetname), no a un `id` del marcatge.
Un giny que una regla anomena necessita `name: "clock"` al seu marcatge.

## La cascada

L'[`style`](../../reference/navkit/widget.md#widgetstyle) d'un giny és un valor calculat, en aquest ordre:

1. l'estil del pare (tots els camps de `Style` s'hereten),
2. les regles que hi corresponen,
3. l'[`inline_style`](../../reference/navkit/widget.md#widgetinline_style) del mateix giny.

Un giny del qual el full no diu res té l'aspecte del seu contenidor. `style` no es pot assignar; canvieu l'estil d'un
sol giny amb el seu estil en línia, o marcant-lo amb una classe:

```python
widget.merge_style("bg: red")        # overlays one property, keeps the rest
widget.inline_style = "fg: white; bold: true"  # replaces the inline style
widget.add_class("warning")          # matches .warning rules
widget.remove_class("warning")
```

Només els atributs reactius canvien l'estil: un `:state` que llegeix un atribut normal correspon una vegada i mai més.

## Parts

El que pinta un giny i que no és un giny propi -- les files d'una llista, el títol d'un marc -- és una part. El giny
declara les seves parts i en passa els estats quan pinta.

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

- `part_style(part, *, classes=(), **states)` pren les classes i els estats de la part; només compten els estats
  certs.
- Una part hereta de l'estil del mateix giny; un estat o una classe del giny pot restringir una part:
  `Panel:active::row`, `EditWindow.modified::title`.
- Un nom de part que el giny no llista a `parts` llança una excepció en el primer pintat.
- Resoleu una part una vegada per fila o per fotograma, no per cel·la.

## Propietats d'estil

Un paràmetre que no és un color -- una vora, un joc de caràcters -- és una
[`StyleProperty`](../../reference/navkit/stylesheet.md#styleproperty) declarada al giny que el llegeix. El valor per
defecte en dona el tipus; `values` limita una paraula clau a un vocabulari. Aquestes no s'hereten.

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

Llegir una propietat d'estil dona la resposta de la cascada; assignar-ne una llança una excepció. Un full que anomena
una propietat que no declara cap giny importat es rebutja, de manera que **un full s'analitza després d'importar els
ginys als quals dona estil**. `Widget.border` (`single`, `double`, ...) i `Widget.caret` (la forma del cursor) estan
declarades a tots els ginys.

## Al marcatge

El bloc `style:` d'un component és el seu estil en línia, amb la mateixa gramàtica de valors del full, variables
incloses:

```nml
from navkit.widget import Widget

StatusLine(Widget):
    name: "status"
    style:
        fg: black
        bg: $accent
```

## Carregar fulls i temes

[`parse(text)`](../../reference/navkit/stylesheet.md#parse) llegeix un full;
[`read(*paths)`](../../reference/navkit/stylesheet.md#read) i [`load(pairs)`](../../reference/navkit/stylesheet.md#load)
en fusionen diversos en ordre. Primer es fusionen les variables de tots, i guanyen les posteriors, de manera que un
tema és un full de definicions de variables carregat després de les regles.

```python
from navkit.stylesheet import read

app.stylesheet = read("app.nss", "themes/dark.nss")  # reactive: the next frame repaints in the new colours
```

Un giny pot portar el seu propi full a [`stylesheet`](../../reference/navkit/widget.md#widgetstylesheet), que llavors
el governa a ell i el seu subarbre en lloc del de l'aplicació.

Les regles de Navigator són `navigator/styles/navigator.nss` (amb `attributes.nss`); cada tema de
`navigator/styles/themes/` en defineix les variables. `load_scheme(theme)` a `navigator/lib/appearance/scheme.py`
importa els ginys i els llegeix en ordre:

```python
from navigator.lib.appearance.scheme import load_scheme

app.stylesheet = load_scheme("nord")
```

`--theme NAME` en tria un en iniciar i `--list-themes` els enumera; les paletes de *Opcions > Colors* de l'usuari i
els temes desats es guarden al costat de `navigator.ini`.
