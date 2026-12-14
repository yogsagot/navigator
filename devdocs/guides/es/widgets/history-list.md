<!-- source: 712ab3f62a2c -->
# HistoryList

La lista de las líneas escritas antes, desplegada sobre una línea de entrada por el botón `▐↓▌` que tiene al lado: el
`THistory` y el `THistoryWindow` de Turbo Vision. Usted coloca el botón, un `History`; la lista, un `HistoryList`, es
lo que este abre. Todos los botones que nombran el mismo `history_id` comparten una lista, guardada en la base de
datos entre sesiones.

![Un cuadro de diálogo "Find" con su historial desplegado sobre la línea y el cursor en la segunda entrada](../../en/widgets/shots/history-list.svg)

## En el marcado

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.history import History
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label

#: Ask what to look for, offering what was looked for before.
FindDialog(Dialog):
    modal_width: 44
    modal_height: 12
    title: "Find"

    Label:
        x: 2
        y: 2
        width: 20
        text: "~T~ext to find"
        link: text

    InputLine:
        id: text
        x: 3
        y: 3
        anchors:
            right: 6

    History:
        link: text
        history_id: "find"
        y: 3
        width: 3
        anchors:
            right: 3
```

El botón va justo después de su línea y la nombra con `link`. Un [Field](field.md) es un título, una línea y este
botón en uno: `history_id: "find"` en un campo es todo lo que hace falta.

## En Python

<!-- shot: 48x14 -->
```python
from navml.history import HISTORY
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.history import History
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label


def example() -> Dialog:
    for earlier in ("TODO", "def render", "class Widget", "import asyncio"):
        HISTORY.add("find", earlier)          # newest first: "import asyncio" on top
    dialog = Dialog(title="Find", modal_width=44, modal_height=12)
    text = InputLine(parent=dialog, x=3, y=3, width=35, value="on_key")
    Label(parent=dialog, x=2, y=2, width=20, text="~T~ext to find", link=text)
    History(parent=dialog, x=38, y=3, width=3, link=text, history_id="find")
    return dialog
```

`HISTORY` es el almacén que usan todos los botones: `add(id, text)` pone una línea arriba (una lista guarda veinte, la
más reciente primero), `entries(id)` lee una, y `remove` y `clear` olvidan. La lista de la imagen la desplegó
`History.open()`, como hace Down en la línea. Primero registró el propio `on_key` de la línea, así que la lista se abre
en la segunda entrada, la anterior.

No hay que hacer nada más para recordar lo escrito: aceptar el diálogo registra cada línea que tiene historial, y
cancelarlo no registra nada. Llame a `button.record()` para hacerlo usted mismo.

### Una lista fija en su lugar

Un botón al que se le da `choices` despliega eso en lugar de un historial: una lista que entrega el programa, como los
usuarios a los que se puede dar un archivo. No registra nada, se abre en la entrada que ya contiene la línea, y al
escribir se busca en ella.

```python
from navml.widgets.dialog.history import History
from navml.widgets.dialog.input_line import InputLine

owner = InputLine(x=3, y=3, width=20, value="root")
users = History(x=23, y=3, width=3, link=owner, choices=["root", "daemon", "www-data", "nobody"])
```

## Propiedades

`History`, el botón:

| Propiedad | Predeterminado | Qué es |
|---|---|---|
| `link` | `None` | El [InputLine](input-line.md) cuyo texto recuerda y reemplaza. |
| `history_id` | `""` | Qué lista; todos los botones que nombran el mismo id la comparten. |
| `choices` | `[]` | Una lista fija que se despliega en lugar del historial, si no está vacía. |

`store` es el `HistoryStore` que lee, `HISTORY` salvo que un programa entregue otro. El `HistoryList` que despliega es
un [ListViewer](list-viewer.md) una columna más ancho que la línea por cada lado y de ocho filas de alto, recortado al
diálogo.

## Eventos y teclas

| Tecla | Qué hace |
|---|---|
| Down en la línea, o un clic en `▐↓▌` | Registra la línea y despliega la lista |
| Enter, un doble clic | Pone la entrada en la línea, seleccionada entera, para que lo que se escriba la reemplace |
| Esc | Cierra la lista; la línea queda como estaba |
| Del | Olvida la entrada bajo el cursor (solo en un historial) |
| Escribir | Busca en una lista `choices`: la primera entrada que empieza así |

## Véase también

- [`History` y `HistoryList` en la referencia de la biblioteca](../../../reference/navml/widgets/dialog/history/history.md#history)
- [Field](field.md), [InputLine](input-line.md), [ListViewer](list-viewer.md)
- [La base de datos](../12-database.md)
