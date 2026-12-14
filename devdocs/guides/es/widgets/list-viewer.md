<!-- source: 5b7e60cc24ee -->
# ListViewer

Una lista desplazable con cursor, dentro de un marco propio: el `TListViewer` de Turbo Vision. Pinta sus propias
filas, así que una fila es cualquier valor, nunca un widget; aparece una barra de desplazamiento en el marco derecho
en cuanto la lista es más larga que sus filas. [TreeView](tree-view.md), [FileList](file-list.md) e
[HistoryList](history-list.md) son listas de este tipo.

![Una lista de esquemas de color en un cuadro de diálogo, con el cursor en "nord"](../../en/widgets/shots/list-viewer.svg)

## En el marcado

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.list_viewer import ListViewer

#: Pick a colour scheme.
SchemeDialog(Dialog):
    modal_width: 36
    modal_height: 14
    title: "Colour scheme"

    Label:
        x: 2
        y: 2
        width: 20
        text: "~S~chemes"
        link: schemes

    ListViewer:
        id: schemes
        framed: False
        x: 3
        y: 3
        height: 6
        anchors:
            right: 3
        items: ["default", "dark", "norton", "nord", "gruvbox", "paper", "phosphor", "sepia"]
```

En un cuadro de diálogo una lista va sin marco propio (`framed: False`), como en DOS Navigator: basta el marco del
diálogo, y la barra de desplazamiento ocupa la última columna. `items` y `cursor` se inicializan, nunca se enlazan:
la lista mueve el cursor por sí misma, y una lista se sustituye, no se modifica en el sitio, para que cuente como
cambiada (`schemes.items = [*schemes.items, "ember"]`).

## En Python

<!-- shot: 42x16 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.list_viewer import ListViewer

SCHEMES = ["default", "dark", "norton", "nord", "gruvbox", "paper", "phosphor", "sepia"]


def example() -> Dialog:
    dialog = Dialog(title="Colour scheme", modal_width=36, modal_height=14)
    schemes = ListViewer(parent=dialog, x=3, y=3, width=30, height=6, framed=False, items=SCHEMES, cursor=3)
    Label(parent=dialog, x=2, y=2, width=20, text="~S~chemes", link=schemes)
    schemes.focus()
    return dialog
```

`selected` es el elemento bajo el cursor (`schemes.selected == "nord"`), o `None` en una lista vacía.

Lo que dice una fila, los rótulos del marco y lo que significa Enter son métodos que se redefinen:

```python
from typing import Any

from navml.widgets.dialog.list_viewer import ListViewer


class SchemeList(ListViewer):
    def row_text(self, index: int, item: Any) -> str:
        return f" {index + 1}. {item}"       # str(item) by default

    def title_text(self) -> str:
        return "Schemes"                     # written into the top frame

    def footer_text(self) -> str:
        return f"{len(self.items)} schemes"  # written into the bottom frame

    async def choose(self) -> bool:
        """Enter, or a double click on a row: close the dialog with it."""
        self.parent.close(self.selected)
        return True
```

## Propiedades

| Propiedad | Predeterminado | Qué es |
|---|---|---|
| `items` | `[]` | Lo que se lista. Se inicializa, nunca se enlaza; se sustituye para cambiarlo. |
| `cursor` | `0` | La fila en la que está el cursor. Se inicializa, nunca se enlaza. |
| `scroll` | `0` | La primera fila mostrada; sigue al cursor por sí sola. |
| `header` | `0` | Líneas reservadas bajo el marco superior, para encabezados de columna. |
| `framed` | `True` | Si la lista dibuja su propio marco; sin él, la barra de desplazamiento ocupa la última columna. |
| `tooltips` | `[]` | Un tooltip por elemento, en el orden de los elementos. |
| `page_keys` | `True` | Si PgUp y PgDn pasan página en la lista; desactivado, pasan hacia fuera (a una vista de pestañas). |
| `error` | `None` | Un mensaje mostrado en lugar de las filas. |

La fila del cursor solo se muestra mientras la lista tiene el teclado.

## Teclas

| Tecla | Qué hace |
|---|---|
| Up, Down | La fila anterior o siguiente |
| PgUp, PgDn | Una página arriba o abajo |
| Home, End | La primera o la última fila |
| Enter | `choose()`: nada, hasta que una subclase lo diga |

Un clic mueve el cursor y un botón mantenido lo arrastra, desplazándose más allá de los bordes; un doble clic es
`choose()`; la rueda desplaza tres filas.

## Véase también

- [`ListViewer` en la referencia de la biblioteca](../../../reference/navml/widgets/dialog/list_viewer/list_viewer.md#listviewer)
- [TreeView](tree-view.md), [FileList](file-list.md), [HistoryList](history-list.md), [ScrollBar](scroll-bar.md)
- [Cuadros de diálogo y controles](../09-dialogs-and-controls.md)
