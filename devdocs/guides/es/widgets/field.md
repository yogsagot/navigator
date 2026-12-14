<!-- source: 42c4982f6bf9 -->
# Field

Un título y la línea que nombra, uno al lado del otro, con un botón `▐↓▌` opcional que despliega las líneas escritas
antes: un [Label](label.md), un [InputLine](input-line.md) y un botón [History](history-list.md) en una fila. La
forma en que la mayoría de los diálogos piden una línea de texto.

![Dos campos en un cuadro de diálogo, el primero con un botón de historial](../../en/widgets/shots/field.svg)

## En el marcado

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field

#: Connect to a server.
ConnectDialog(Dialog):
    modal_width: 50
    modal_height: 11
    title: "Connect"

    Field:
        id: host
        y: 2
        anchors:
            left: 2
            right: 2
        label_text: "~H~ost"
        label_width: 8
        history_id: "connect_host"

    Field:
        id: user
        y: 4
        anchors:
            left: 2
            right: 2
        label_text: "~U~ser"
        label_width: 8
```

Un campo tiene una fila de alto; no escriba `height: 1`. Las líneas escritas en campos con el mismo `history_id` las
ofrecen todos ellos; OK registra la línea, Cancel no.

## En Python

<!-- shot: 56x13 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field


def example() -> Dialog:
    dialog = Dialog(title="Connect", modal_width=50, modal_height=11)
    host = Field(parent=dialog, x=2, y=2, width=46, label_text="~H~ost", label_width=8,
                 history_id="connect_host")
    host.value = "example.org"
    user = Field(parent=dialog, x=2, y=4, width=46, label_text="~U~ser", label_width=8)
    user.choices = ["root", "juris"]          # a fixed list instead of a history
    return dialog
```

`value` llega a la línea de dentro (`field.entry.value`) en ambos sentidos; léalo desde `accept()`.

## Propiedades

| Propiedad | Predeterminado | Qué es |
|---|---|---|
| `value` | `""` | El texto de la línea (un alias de `entry.value`). |
| `label_text` | `""` | El título, con un tramo `~A~`. |
| `label_width` | `12` | Las columnas que ocupa el título antes de que empiece la línea. |
| `history_id` | `""` | El historial en el que la línea guarda lo escrito; nombrar uno muestra el botón `▐↓▌`, que ocupa tres columnas. |
| `choices` | `[]` | Una lista fija que despliega el botón en lugar de un historial. |
| `key` | `""` | Lo que edita el campo, por nombre, para una página que inicializa y recoge sus campos. |

Sus partes tienen id: `caption` (el `Label`), `entry` (el `InputLine`) y `history` (el botón).

## Teclas

| Tecla | Qué hace |
|---|---|
| Alt+letra | Pone el teclado en la línea; la letra es la que marca el título |
| Down | Despliega el historial o las opciones |

Todas las demás teclas son las del [InputLine](input-line.md).

## Véase también

- [`Field` en la referencia de la biblioteca](../../../reference/navml/widgets/dialog/field/field.md#field)
- [InputLine](input-line.md), [Label](label.md), [HistoryList](history-list.md), [MaskedField](masked-field.md)
- [Cuadros de diálogo y controles](../09-dialogs-and-controls.md)
