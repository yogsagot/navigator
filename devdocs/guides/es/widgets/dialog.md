<!-- source: 1cf80c3f3072 -->
# Dialog

Un cuadro modal, con marco y centrado, con una fila de botones y una respuesta: el `TDialog` de Turbo Vision. Todos
los demás controles de este escaparate suelen vivir en uno. Un diálogo es un [Modal](modal.md) con botones.

![Un cuadro de diálogo que pregunta si se borra un archivo, con Yes y No](../../en/widgets/shots/dialog.svg)

## En el marcado

```nml
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText

#: Ask before erasing a file.
EraseDialog(Dialog):
    modal_width: 44
    modal_height: 10
    title: "Erase"
    buttons: "yes-no"
    help_topic: "file-operations.md#erase"

    StaticText:
        x: 2
        y: 2
        anchors:
            right: 2
        text: "Erase readme.txt?"

    CheckBoxes:
        id: options
        x: 2
        y: 4
        height: 1
        anchors:
            right: 2
        items: ["~W~ipe the contents first"]
```

## En Python

<!-- shot: 50x12 -->
```python
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText


def example() -> Dialog:
    dialog = Dialog(title="Erase", buttons="yes-no", modal_width=44, modal_height=10)
    StaticText(parent=dialog, x=2, y=2, width=40, text="Erase readme.txt?")
    CheckBoxes(parent=dialog, x=2, y=4, width=40, height=1, items=["~W~ipe the contents first"])
    return dialog
```

## Ejecutarlo y leer la respuesta

`execute(app)` muestra el diálogo y responde cuando se cierra. Un manejador nunca lo espera con `await`: inicia una
tarea que lo hace, o el bucle de fotogramas se bloquea.

```python
from navkit.widget import Widget
from navml.widgets.dialog.dialog import Dialog


class Files(Widget):
    async def on_erase(self, event) -> bool:
        self.spawn(self._erase())            # start it; do not await it here
        return True

    async def _erase(self) -> None:
        dialog = Dialog(title="Erase", prompt="Erase readme.txt?", buttons="yes-no")
        if await dialog.execute(self.application):
            ...                              # Yes
```

Lo que responde depende de la fila de botones; OK responde lo que devuelva `accept()`:

```python
from typing import Any

from navml.widgets.dialog.dialog import Dialog


class RenameDialog(Dialog):
    def valid(self) -> bool:
        return bool(self.name.value.strip())    # False keeps the dialog open

    def accept(self) -> Any:
        return self.name.value.strip()          # what OK answers
```

## Propiedades

| Propiedad | Predeterminado | Qué es |
|---|---|---|
| `title` | `""` | El título en el borde superior. |
| `buttons` | `"ok-cancel"` | La fila: `ok`, `ok-cancel`, `ok-cancel-help`, `yes-no`, `yes-no-cancel` o `none`. |
| `prompt` | `""` | Una línea de texto sobre los botones. |
| `modal_width`, `modal_height` | `50`, `10` | El tamaño que pide; se centra. |
| `first_focus` | `None` | El control al que va primero el teclado. |
| `help_topic` | `""` | Lo que muestra F1 mientras el teclado está aquí dentro. |
| `closable` | `True` | Si se pinta la esquina `[■]` y si esta lo cierra. |
| `close_on_outside_click` | `False` | Si un clic fuera lo cancela, como hace Esc. |
| `buttons_row` | la suya propia | Los botones propios del diálogo, los últimos en el orden de tabulación; enumere los suyos con `buttons: "none"`. |

| Respuesta | Fila |
|---|---|
| `accept()` / `None` | OK / Cancel o Esc |
| `True` / `False` / `None` | Yes / No / Cancel o Esc |

## Teclas

| Tecla | Qué hace |
|---|---|
| Tab, Shift+Tab | El control siguiente o el anterior; los botones del diálogo van al final |
| Alt+letra | El control cuyo título marca esa letra con `~` |
| Enter | El botón predeterminado (OK, Yes) |
| Esc | Cancelar: el diálogo responde `None` |

## Véase también

- [`Dialog` en la referencia de la biblioteca](../../../reference/navml/widgets/dialog/dialog/dialog.md#dialog)
- [Modal](modal.md), [ButtonRow](button-row.md), [GroupBox](group-box.md)
- [Cuadros de diálogo y controles](../09-dialogs-and-controls.md)
