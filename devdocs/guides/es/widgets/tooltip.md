<!-- source: 9c2100ae9b4a -->
# Tooltip

El cuadro en que se muestra el `tooltip` de un widget: navkit pone uno junto al puntero cuando el ratón se ha
detenido sobre un widget que lo tiene, y lo quita con la siguiente entrada. Shift+F11 muestra el tooltip de donde
está el teclado, para un terminal que no informa de un puntero en reposo y para quien no echa mano del ratón. Usted
da el texto; la aplicación hace el cuadro.

![Un cuadro de diálogo con el foco en su segunda casilla y su tooltip mostrado debajo](../../en/widgets/shots/tooltip.svg)

## En el marcado

`tooltip` es una propiedad de todo widget, así que es una línea dondequiera que se declare el widget:

```nml
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog

#: Copy's options, each explained by a tooltip.
CopyOptions(Dialog):
    modal_width: 40
    modal_height: 9
    title: "Copy"
    buttons: "ok"

    CheckBoxes:
        x: 3
        y: 2
        width: 34
        height: 2
        items: ["~K~eep dates", "Copy ~a~ccess rights"]
        tooltips: ["The copy gets the original's times", "Owner, group and mode as the original's"]
        tooltip: "How the copies are made"
```

Un cluster admite un tooltip por elemento (`tooltips`); un elemento sin el suyo muestra el `tooltip` del propio
cluster. Un widget sin tooltip muestra lo que diga el ancestro más cercano que tenga uno.

## En Python

<!-- shot: 60x11 -->
```python
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog


def example() -> Dialog:
    dialog = Dialog(title="Copy", buttons="ok", modal_width=40, modal_height=9)
    options = CheckBoxes(parent=dialog, x=3, y=2, width=34, height=2,
                         items=["~K~eep dates", "Copy ~a~ccess rights"])
    options.tooltips = ["The copy gets the original's times", "Owner, group and mode as the original's"]
    options.tooltip = "How the copies are made"
    return dialog
```

La imagen es Shift+F11 pulsado sobre la segunda casilla: `app.show_focus_tooltip()` hace lo mismo desde el código.
Un widget que pinta varias cosas responde según el lugar, sobrescribiendo `tooltip_at(x, y)`, y dice dónde está el
teclado entre ellas con `tooltip_anchor()`:

```python
from navkit.widget import Widget


class Ruler(Widget):
    def tooltip_at(self, x: int, y: int) -> str:
        return f"Column {x + 1}"

    def tooltip_anchor(self) -> tuple[int, int]:
        return (0, 0)
```

## Teclas en un tooltip

Una cadena simple se muestra tal cual, con tildes y todo, así que una ruta nunca necesita escapes. Para destacar una
tecla con el color `key` del tooltip, construya el texto con `with_keys`, que lo convierte en `Markup`:

```python
from navkit.tooltip import lines, plain, with_keys

text = with_keys("Close the window", "Ctrl-F4")
assert plain(text) == "Close the window (Ctrl-F4)"
both = lines(text, "Nothing to close")      # a line each
assert plain(both) == "Close the window (Ctrl-F4)\nNothing to close"
```

## Propiedades

| En cualquier widget | Qué es |
|---|---|
| `tooltip` | Lo que muestra el ratón detenido sobre él; `""` para nada. |
| `tooltip_passes` | Si, sin uno propio, deja que respondan sus ancestros. `False` en la barra de desplazamiento de una lista. |
| `tooltip_at(x, y)` | El tooltip en un punto de sus propias coordenadas: `tooltip`, salvo que se sobrescriba. |
| `tooltip_anchor()` | Dónde está el teclado en él, para Shift+F11: el cursor de texto, si no la esquina. |

| En la aplicación | Qué es |
|---|---|
| `tooltip_delay` | Milisegundos que el puntero reposa antes de que aparezca el cuadro. |
| `show_focus_tooltip()` | Muestra ahora el tooltip del teclado; `False` donde no hay ninguno. |

El propio widget `Tooltip` tiene `text` (una línea por cada `\n`) y `anchor`, la celda del puntero. Se coloca una
celda por debajo y a la derecha del ancla, o a la izquierda o por encima donde se saldría del borde, y ajusta las
líneas más anchas que la pantalla. Su parte `::key` colorea las teclas nombradas en `Markup`.

## Véase también

- [`Tooltip` en la referencia de la biblioteca](../../../reference/navkit/tooltip.md#tooltip)
- [Toast](toast.md), un cuadro que desaparece solo
- [Widget](widget.md), donde se declara `tooltip`
