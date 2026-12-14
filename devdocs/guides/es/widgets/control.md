<!-- source: bb334b16b18d -->
# Control

La base de todo aquello a lo que un cuadro de diálogo puede llevar el teclado: la vista enfocable de Turbo Vision. Un
`Control` es un [Widget](widget.md) que recibe el foco salvo que esté desactivado, responde a su letra `~X~` y toma
sus propiedades declaradas como argumentos con nombre del constructor. Se hereda de él para un control que la
biblioteca no tiene.

![Un cuadro de diálogo con un selector de cantidad, construido sobre Control, y un botón OK](../../en/widgets/shots/control.svg)

## En el marcado

La mitad de marcado de un control declara lo que contiene; cómo se pinta y qué hacen las teclas corresponde a la
mitad escrita a mano (`stepper.py` junto a `stepper.nml`):

```nml
from navml.widgets.dialog.control import Control

#: A number changed with the arrows, between two bounds.
Stepper(Control):
    class default_height: 1

    #: The caption, with its ~letter~.
    property text: ""
    property value: 1
    property minimum: 0
    property maximum: 99
```

Colocado en un cuadro de diálogo es como cualquier control: `Stepper:` con `text: "~Q~uantity"`, `value: 3`, y el
orden de Tab del diálogo, su letra y `disabled` funcionan de inmediato.

## En Python

<!-- shot: 40x10 -->
```python
from navkit.events import KeyEvent
from navkit.reactive import reactive
from navkit.screen import Surface
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.control import Control
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import draw_caption


class Stepper(Control):
    """A number changed with the arrows, between two bounds."""

    text: str = reactive("")
    value: int = reactive(1)
    minimum: int = reactive(0)
    maximum: int = reactive(99)

    parts = ("shortcut", "value")
    default_height = 1

    def render(self, surface: Surface) -> None:
        surface.fill(0, 0, self.width, self.height, " ", self.style)
        used = draw_caption(surface, 0, 0, self.text, self.style, self.part_style("shortcut"))
        surface.draw_text(used + 1, 0, f" ◄ {self.value:>2} ► ", self.part_style("value"))

    async def on_key(self, event: KeyEvent) -> bool:
        if self.inert:
            return False
        if event.key in ("left", "-"):
            self.value = max(self.minimum, self.value - 1)
        elif event.key in ("right", "plus"):
            self.value = min(self.maximum, self.value + 1)
        else:
            return False
        return True


def example() -> Dialog:
    dialog = Dialog(title="Order", buttons="none", modal_width=34, modal_height=8)
    Stepper(parent=dialog, x=3, y=2, width=24, text="~Q~uantity", value=3, maximum=10)
    Button("~O~K", parent=dialog, x=11, y=4, width=10, height=2, default=True)
    return dialog
```

`take_declared` es lo que hace funcionar `Stepper(value=3)`: cada valor reactivo que la clase declara es un argumento
con nombre. El primer control del diálogo recibe el teclado, así que la imagen muestra el selector con el foco.

Una hoja de estilos le da estilo por su nombre de clase, sus partes y sus estados (las propias variables del tema lo
mantienen con el aspecto del diálogo):

```nss
Stepper                  { fg: $dialog-label-normal-fg; bg: $dialog-label-normal-bg }
Stepper::shortcut        { fg: $dialog-label-shortcut-fg }
Stepper::value           { fg: $dialog-input-normal-fg; bg: $dialog-input-normal-bg }
Stepper:focused::value   { fg: $dialog-input-selected-fg; bg: $dialog-input-selected-bg }
```

## Lo que añade a Widget

| Nombre | Qué es |
|---|---|
| `accepts_focus` | Atributo de clase: si recibiría el teclado estando activado. `False` en un [Label](label.md). |
| `disabled` | Lo saca del orden de Tab y lo pone en gris; `inert` es verdadero mientras él o un antecesor está desactivado. |
| `can_focus` | Enlazado a `accepts_focus and not inert`: se lee, no se asigna. |
| `key` | Lo que edita, por nombre, para una página que rellena y recoge sus controles por él. |
| `shortcut` | Calculado: la `~letra~` de su `text`, en minúscula, o `""`. |
| `shortcut_match(letter)` | Si la letra le llega ahora. |
| `activate(letter)` | Lo que hace la letra: dar el foco, salvo que una subclase diga más (un botón se pulsa). |
| `on_mouse_click` | Da el foco con una pulsación izquierda y no reclama nada: llámelo primero desde una redefinición. |

`parse_shortcut("~O~K")` da `("OK", 0, "o")`; `shortcut_runs` y `draw_caption` pintan un rótulo con su letra
resaltada en una sola llamada.

## Véase también

- [`Control` en la referencia de la biblioteca](../../../reference/navml/widgets/dialog/control/control.md#control)
- [Cluster](cluster.md), el control que hay detrás de las casillas de verificación y los botones de opción
- [Widget](widget.md), y [Cuadros de diálogo y controles](../09-dialogs-and-controls.md)
