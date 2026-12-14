<!-- source: a743ccc0260b -->
# Modal

Un cuadro fijo, centrado y con marco que retiene toda la entrada hasta que se cierra: el marco, el título y el icono de cierre que tiene todo [Dialog](dialog.md), sin los botones ni la respuesta. Úselo para un cuadro que muestra algo y que el código retira, como un «espere, por favor»; use un `Dialog` para todo lo que pregunta.

![Un cuadro modal que dice que está leyendo un directorio](../../en/widgets/shots/modal.svg)

## En el marcado

```nml
from navml.widgets.dialog.modal import Modal
from navml.widgets.dialog.static_text import StaticText

#: Shown while a long read runs; taken down by code.
WaitBox(Modal):
    modal_width: 40
    modal_height: 6
    title: "Please wait"
    closable: False

    StaticText:
        x: 2
        y: 2
        anchors:
            right: 2
        text: "Reading /usr/share..."
```

El tamaño está enlazado a `modal_width` y `modal_height`, y el cuadro se centra: asigne esos, nunca `width` ni `height`, o el cuadro se estirará a toda la pantalla al mostrarse.

## En Python

<!-- shot: 50x10 -->
```python
from navml.widgets.dialog.modal import Modal
from navml.widgets.dialog.static_text import StaticText


def example() -> Modal:
    box = Modal(title="Please wait", modal_width=40, modal_height=6, closable=False)
    StaticText(parent=box, x=2, y=2, width=36, text="Reading /usr/share...")
    return box
```

Un modal no tiene `execute()`: se muestra con el `overlay()` de la aplicación y se retira con `close()`. Mientras está visible, las teclas y los clics fuera de él no llegan a nada, y al cerrarse el foco vuelve a donde estaba.

```python
from navkit.widget import Widget
from navml.widgets.dialog.modal import Modal


class Reader(Widget):
    async def on_read(self, event) -> bool:
        self.wait = self.application.overlay(Modal(title="Please wait", modal_width=40, modal_height=6))
        self.spawn(self._read())
        return True

    async def _read(self) -> None:
        ...                      # the long work, on a thread
        self.wait.close()        # take the box down
```

## Propiedades

| Propiedad | Predeterminado | Qué es |
|---|---|---|
| `title` | `""` | Centrado en el borde superior, con un espacio a cada lado. |
| `modal_width`, `modal_height` | `50`, `10` | El tamaño que pide; se centra. |
| `closable` | `True` | Si se pinta la esquina `[■]` y un clic en ella cierra el cuadro. |
| `first_focus` | `None` | El control al que va primero el teclado, o el primero del orden de tabulación. |
| `help_topic` | `""` | Lo que muestra F1 mientras el teclado está aquí dentro. |

Propiedades de estilo: `border` (`double` de forma predeterminada) y las partes `::title` e `::icon`. Un modal proyecta sombra.

## Teclas

| Tecla | Qué hace |
|---|---|
| Alt+letra | Activa el control cuyo título marca esa letra con `~` |

Tab y Esc son cosa de un [Dialog](dialog.md); un modal sin más se los deja a sus controles.

## Véase también

- [`Modal` en la referencia de la biblioteca](../../../reference/navml/widgets/dialog/modal/modal.md#modal)
- [Dialog](dialog.md), [Window](window.md)
- [Cuadros de diálogo y controles](../09-dialogs-and-controls.md)
