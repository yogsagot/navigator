<!-- source: 315cf2589486 -->
# Follas de estilos

As cores nunca se escriben no código. Un widget pinta con `self.style` ou `self.part_style(...)`, e unha folla de
estilos `.nss` di que son. A linguaxe ten a forma de CSS: selectores, chaves e unha cascada por especificidade.

## Unha folla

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

As declaracións son os campos de [`Style`](../../reference/navkit/style.md#style) -- `fg`, `bg`, `bold`, `dim`,
`italic`, `underline`, `reverse`, `strike` -- ou unha propiedade que declara un widget (véxase máis abaixo). Os
valores son literais:

| Tipo | Escritura |
|---|---|
| cor con nome | `black` ... `light_gray`, `dark_gray` ... `white` (os dezaseis nomes VGA) |
| índice da paleta | `0` a `255` |
| cor real (true colour) | `#0088ff`, `rgb(0, 136, 255)` |
| a propia do terminal | `default` (en `fg` e `bg`) |
| indicador | `true`, `false` |
| variable | `$name` |

Unha propiedade descoñecida, un valor que non se pode ler ou unha variable sen definir é un erro que indica a liña.

## Selectores

| Selector | Corresponde a |
|---|---|
| `Panel` | un widget cuxa clase, ou unha clase base, se chama `Panel` |
| `.default` | un widget que ten esa clase en `classes` |
| `:focused` | un widget cuxo atributo con ese nome é verdadeiro (`focused`, `focus_within`, `hovered`, `inert` ou calquera atributo reactivo seu) |
| `:not(.hidden)` | a negación dun selector composto |
| `#clock` | un widget cuxo `name` é `clock` |
| `Panel::row` | unha *parte* que pinta o widget, non un widget |
| `Dialog Button`, `Dialog > Button` | descendente, fillo |

A especificidade é a de CSS: nomes, despois clases e estados, despois tipos. Nun empate gaña a regra cargada máis
tarde. Non hai `!important`.

`#name` corresponde ao [`Widget.name`](../../reference/navkit/widget.md#widgetname) reactivo, non a un `id` do
marcado. Un widget que nomea unha regra necesita `name: "clock"` no seu marcado.

## A cascada

O [`style`](../../reference/navkit/widget.md#widgetstyle) dun widget é un valor calculado, nesta orde:

1. o estilo do pai (todos os campos de `Style` hérdanse),
2. as regras que corresponden,
3. o propio [`inline_style`](../../reference/navkit/widget.md#widgetinline_style) do widget.

Un widget do que a folla non di nada parécese ao seu contedor. A `style` non se lle pode asignar nada; cambie o estilo
dun só widget co seu estilo en liña, ou marcándoo cunha clase:

```python
widget.merge_style("bg: red")        # overlays one property, keeps the rest
widget.inline_style = "fg: white; bold: true"  # replaces the inline style
widget.add_class("warning")          # matches .warning rules
widget.remove_class("warning")
```

Só os atributos reactivos cambian o estilo: un `:state` que le un atributo simple corresponde unha vez e nunca máis.

## Partes

O que pinta un widget sen ser un widget propio -- as filas dunha lista, o título dun marco -- é unha parte. O widget
declara as súas partes e pasa os seus estados cando pinta.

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

- `part_style(part, *, classes=(), **states)` recibe as clases e os estados da parte; só contan os estados verdadeiros.
- Unha parte herda do propio estilo do widget; un estado ou unha clase do propio widget pode restrinxir unha parte:
  `Panel:active::row`, `EditWindow.modified::title`.
- Un nome de parte que o widget non inclúe en `parts` lanza unha excepción no primeiro pintado.
- Resolva unha parte unha vez por fila ou fotograma, non por cela.

## Propiedades de estilo

Unha opción que non é unha cor -- un bordo, un conxunto de caracteres -- é unha
[`StyleProperty`](../../reference/navkit/stylesheet.md#styleproperty) declarada no widget que a le. O valor por
defecto dá o tipo; `values` limita unha palabra clave a un vocabulario. Estas non se herdan.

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

Ler unha propiedade de estilo dá a resposta da cascada; asignarlle un valor lanza unha excepción. Unha folla que nomea
unha propiedade que ningún widget importado declara rexéitase, así que **unha folla analízase despois de importar os
widgets aos que dá estilo**. `Widget.border` (`single`, `double`, ...) e `Widget.caret` (a forma do cursor) están
declaradas en todos os widgets.

## No marcado

O bloque `style:` dun compoñente é o seu estilo en liña, na mesma gramática de valores da folla, variables incluídas:

```nml
from navkit.widget import Widget

StatusLine(Widget):
    name: "status"
    style:
        fg: black
        bg: $accent
```

## Cargar follas e temas

[`parse(text)`](../../reference/navkit/stylesheet.md#parse) le unha folla;
[`read(*paths)`](../../reference/navkit/stylesheet.md#read) e [`load(pairs)`](../../reference/navkit/stylesheet.md#load)
combinan varias en orde. As variables de todas elas combínanse primeiro, e gañan as posteriores, así que un tema é
unha folla de definicións de variables cargada despois das regras.

```python
from navkit.stylesheet import read

app.stylesheet = read("app.nss", "themes/dark.nss")  # reactive: the next frame repaints in the new colours
```

Un widget pode traer a súa propia folla en [`stylesheet`](../../reference/navkit/widget.md#widgetstylesheet), que
entón o goberna a el e á súa subárbore en vez da da aplicación.

As regras de Navigator están en `navigator/styles/navigator.nss` (con `attributes.nss`); cada tema de
`navigator/styles/themes/` define as variables. `load_scheme(theme)` en `navigator/lib/appearance/scheme.py` importa
os widgets e le as follas en orde:

```python
from navigator.lib.appearance.scheme import load_scheme

app.stylesheet = load_scheme("nord")
```

`--theme NAME` escolle un ao iniciar e `--list-themes` lista os seus nomes; as paletas de *Opcións > Cores* do usuario
e os temas gardados están xunto a `navigator.ini`.
