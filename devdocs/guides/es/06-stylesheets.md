<!-- source: 315cf2589486 -->
# Hojas de estilos

Los colores nunca se escriben en el código. Un widget pinta con `self.style` o `self.part_style(...)`, y una hoja de
estilos `.nss` dice qué son. El lenguaje tiene la forma de CSS: selectores, llaves y una cascada por especificidad.

## Una hoja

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

Las declaraciones son los campos de [`Style`](../../reference/navkit/style.md#style) -- `fg`, `bg`, `bold`, `dim`,
`italic`, `underline`, `reverse`, `strike` -- o una propiedad que declara un widget (véase más abajo). Los valores son
literales:

| Tipo | Escritura |
|---|---|
| color con nombre | `black` ... `light_gray`, `dark_gray` ... `white` (los dieciséis nombres VGA) |
| índice de paleta | de `0` a `255` |
| color verdadero | `#0088ff`, `rgb(0, 136, 255)` |
| el propio del terminal | `default` (en `fg` y `bg`) |
| indicador | `true`, `false` |
| variable | `$name` |

Una propiedad desconocida, un valor ilegible o una variable sin definir es un error que indica la línea.

## Selectores

| Selector | Coincide con |
|---|---|
| `Panel` | un widget cuya clase, o una clase base, se llama `Panel` |
| `.default` | un widget con esa clase en `classes` |
| `:focused` | un widget cuyo atributo con ese nombre es verdadero (`focused`, `focus_within`, `hovered`, `inert` o cualquier atributo reactivo suyo) |
| `:not(.hidden)` | la negación de un compuesto |
| `#clock` | un widget cuyo `name` es `clock` |
| `Panel::row` | una *parte* que pinta el widget, no un widget |
| `Dialog Button`, `Dialog > Button` | descendiente, hijo |

La especificidad es la de CSS: nombres, luego clases y estados, luego tipos. Un empate lo gana la regla cargada más
tarde. No existe `!important`.

`#name` coincide con el [`Widget.name`](../../reference/navkit/widget.md#widgetname) reactivo, no con un `id` del
marcado. Un widget al que nombra una regla necesita `name: "clock"` en su marcado.

## La cascada

El [`style`](../../reference/navkit/widget.md#widgetstyle) de un widget se calcula en este orden:

1. el estilo del padre (todos los campos de `Style` se heredan),
2. las reglas que coinciden,
3. el propio [`inline_style`](../../reference/navkit/widget.md#widgetinline_style) del widget.

Un widget del que la hoja no dice nada se ve como su contenedor. `style` no se puede asignar; para cambiar el
estilo de un solo widget, use su estilo en línea o márquelo con una clase:

```python
widget.merge_style("bg: red")        # overlays one property, keeps the rest
widget.inline_style = "fg: white; bold: true"  # replaces the inline style
widget.add_class("warning")          # matches .warning rules
widget.remove_class("warning")
```

Solo los atributos reactivos cambian el estilo: un `:state` que lee un atributo normal coincide una vez y nunca más.

## Partes

Lo que un widget pinta y no es un widget propio -- las filas de una lista, el título de un marco -- es una parte. El
widget declara sus partes y pasa sus estados al pintar.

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

- `part_style(part, *, classes=(), **states)` recibe las clases y los estados de la parte; solo cuentan los estados
  verdaderos.
- Una parte hereda del estilo propio del widget; un estado o una clase del propio widget pueden acotar una parte:
  `Panel:active::row`, `EditWindow.modified::title`.
- Un nombre de parte que el widget no incluye en `parts` lanza una excepción al primer pintado.
- Resuelva una parte una vez por fila o por fotograma, no por celda.

## Propiedades de estilo

Un ajuste que no es un color -- un borde, un juego de caracteres -- es una
[`StyleProperty`](../../reference/navkit/stylesheet.md#styleproperty) declarada en el widget que la lee. El valor
predeterminado da el tipo; `values` limita una palabra clave a un vocabulario. Estas no se heredan.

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

Leer una propiedad de estilo da la respuesta de la cascada; asignarla lanza una excepción. Una hoja que nombra una
propiedad que ningún widget importado declara se rechaza, así que **una hoja se analiza después de importar los
widgets a los que da estilo**. `Widget.border` (`single`, `double`, ...) y `Widget.caret` (la forma del cursor) están
declaradas en todos los widgets.

## En el marcado

El bloque `style:` de un componente es su estilo en línea, con la propia gramática de valores de la hoja, variables
incluidas:

```nml
from navkit.widget import Widget

StatusLine(Widget):
    name: "status"
    style:
        fg: black
        bg: $accent
```

## Cargar hojas y temas

[`parse(text)`](../../reference/navkit/stylesheet.md#parse) lee una hoja;
[`read(*paths)`](../../reference/navkit/stylesheet.md#read) y [`load(pairs)`](../../reference/navkit/stylesheet.md#load)
combinan varias en orden. Primero se combinan las variables de todas ellas, ganando las posteriores, así que un tema
es una hoja de definiciones de variables cargada después de las reglas.

```python
from navkit.stylesheet import read

app.stylesheet = read("app.nss", "themes/dark.nss")  # reactive: the next frame repaints in the new colours
```

Un widget puede traer su propia hoja en [`stylesheet`](../../reference/navkit/widget.md#widgetstylesheet), que
entonces lo rige a él y a su subárbol en lugar de la de la aplicación.

Las reglas de Navigator están en `navigator/styles/navigator.nss` (con `attributes.nss`); cada tema de
`navigator/styles/themes/` define las variables. `load_scheme(theme)` en `navigator/lib/appearance/scheme.py` importa
los widgets y las lee en orden:

```python
from navigator.lib.appearance.scheme import load_scheme

app.stylesheet = load_scheme("nord")
```

`--theme NAME` elige uno al iniciar y `--list-themes` los enumera; las paletas de Opciones > Colores del usuario y
los temas guardados están junto a `navigator.ini`.
