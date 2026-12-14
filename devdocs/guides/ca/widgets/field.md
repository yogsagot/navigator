<!-- source: 42c4982f6bf9 -->
# Field

Un rètol i la línia que anomena, l'un al costat de l'altra, amb un botó `▐↓▌` opcional que desplega les línies
escrites abans: un [Label](label.md), una [InputLine](input-line.md) i un botó de [History](history-list.md) en una
fila. La manera com la majoria de diàlegs demanen una línia de text.

![Dos camps en un diàleg, el primer amb un botó d'historial](../../en/widgets/shots/field.svg)

## En marcatge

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

Un camp fa una fila d'alçada; no escriviu `height: 1`. Les línies escrites als camps d'un mateix `history_id` les
ofereixen tots ells; OK desa la línia, Cancel·la no.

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

`value` arriba a la línia de dins (`field.entry.value`) en tots dos sentits; llegiu-lo des d'`accept()`.

## Propietats

| Propietat | Per defecte | Què és |
|---|---|---|
| `value` | `""` | El text de la línia (un àlies d'`entry.value`). |
| `label_text` | `""` | El rètol, amb un sol tram `~A~`. |
| `label_width` | `12` | Les columnes que ocupa el rètol abans que comenci la línia. |
| `history_id` | `""` | L'historial on la línia desa el que es recorda; si se n'anomena un, es mostra el botó `▐↓▌`, que ocupa tres columnes. |
| `choices` | `[]` | Una llista fixa que el botó desplega en lloc d'un historial. |
| `key` | `""` | Què edita el camp, pel nom, per a una pàgina que inicialitza i recull els seus camps. |

Les seves parts tenen identificadors: `caption` (el `Label`), `entry` (la `InputLine`) i `history` (el botó).

## Tecles

| Tecla | Què fa |
|---|---|
| Alt+lletra | Posa el teclat a la línia; la lletra és la que marca el rètol |
| Down | Desplega l'historial o les opcions |

Totes les altres tecles són les de la [InputLine](input-line.md).

## Vegeu també

- [`Field` a la referència de la biblioteca](../../../reference/navml/widgets/dialog/field/field.md#field)
- [InputLine](input-line.md), [Label](label.md), [HistoryList](history-list.md), [MaskedField](masked-field.md)
- [Quadres de diàleg i controls](../09-dialogs-and-controls.md)
