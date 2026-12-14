<!-- source: c05477d6bb32 -->
# Button

Un recuadro pulsable con un título centrado y una sombra de medio bloque: el `TButton` de Turbo Vision tal como lo dibuja DOS Navigator. `►` y `◄` marcan el botón que pulsaría Enter. Al pulsarlo, solicita su `command` o emite un clic.

![Un cuadro de diálogo con un botón Browse junto a un campo, encima de OK y Cancel](../../en/widgets/shots/button.svg)

## En el marcado

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field

#: Pick a directory to copy into.
TargetDialog(Dialog):
    modal_width: 50
    modal_height: 10
    title: "Copy"

    Field:
        id: target
        y: 2
        anchors:
            left: 2
            right: 2
        label_text: "~T~o"
        label_width: 4

    Button:
        id: browse
        x: 2
        y: 4
        width: 14
        height: 2
        text: "~B~rowse..."
        on_click: root.close("browse")
```

Un botón ocupa dos filas de alto (su cara y su sombra) y una columna más de ancho que su cara. `on_click:` es un manejador de una sola línea; sin esa línea, un clic en un hijo con `id` llega a la mitad en Python como `on_<id>_click`:

```python
from navkit.events import Event
from navml.widgets.dialog.dialog import Dialog


class TargetDialog(Dialog):
    async def on_browse_click(self, event: Event) -> bool:
        self.target.value = "/srv/backup/"
        return True
```

## En Python

<!-- shot: 56x12 -->
```python
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field


def example() -> Dialog:
    dialog = Dialog(title="Copy", modal_width=50, modal_height=10)
    target = Field(parent=dialog, x=2, y=2, width=46, label_text="~T~o", label_width=4)
    target.value = "/srv/backup/"
    Button("~B~rowse...", parent=dialog, x=2, y=4, width=14, height=2)
    return dialog
```

Un botón que ejecuta un comando en lugar de emitir un clic lo recibe como `command=`: una clase o instancia de comando, que se solicita igual que lo haría una tecla o un elemento de menú.

## Propiedades

| Propiedad | Predeterminado | Qué es |
|---|---|---|
| `text` | `""` | El título, con una secuencia `~A~` que marca la letra que lo pulsa. |
| `default` | `False` | Si Enter pulsa este botón desde cualquier parte del cuadro de diálogo. Uno por cuadro de diálogo. |
| `command` | `None` | Una clase o instancia de comando que se solicita al pulsarlo; `None` emite un clic en su lugar. |
| `flat` | `False` | Se dibuja sin sombra, con la cara llenando el rectángulo: un botón pequeño de una fila junto a una línea. |
| `down` | `False` | Si se dibuja pulsado: mantenido bajo el ratón o bajo Space. |

## Eventos y teclas

| Evento | Cuándo |
|---|---|
| `ClickEvent` (`on_click`) | Al pulsarlo con Enter, Space, su Alt+letra o un clic, si no tiene `command` |

| Tecla | Qué hace |
|---|---|
| Enter, Space | Lo pulsa; Space hace clic al soltarla |
| Alt+letra | Toma el teclado y lo pulsa, desde cualquier parte del cuadro de diálogo |
| Left, Up, Right, Down | Lleva el teclado al botón vecino de la fila |

El clic llega cuando se suelta el botón del ratón sobre él. Su tooltip nombra las teclas que lo pulsan.

## Véase también

- [`Button` en la referencia de la biblioteca](../../../reference/navml/widgets/dialog/button/button.md#button)
- [ButtonRow](button-row.md), [Dialog](dialog.md)
- [Cuadros de diálogo y controles](../09-dialogs-and-controls.md), [Eventos, comandos y teclas](../05-events-commands-keys.md)
