<!-- source: 42c4982f6bf9 -->
# Field

Una didascalia e la riga che nomina, affiancate, con un pulsante `▐↓▌` facoltativo che apre le righe digitate prima:
un [Label](label.md), un [InputLine](input-line.md) e un pulsante [History](history-list.md) in fila. Il modo in cui la
maggior parte delle finestre di dialogo chiede una riga di testo.

![Due campi in una finestra di dialogo, il primo con un pulsante della cronologia](../../en/widgets/shots/field.svg)

## Nel markup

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

Un campo è alto una riga; non scrivere `height: 1`. Le righe digitate nei campi con lo stesso `history_id` sono
offerte da tutti loro; OK registra la riga, Annulla no.

## In Python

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

`value` raggiunge la riga interna (`field.entry.value`) in entrambe le direzioni; leggilo da `accept()`.

## Proprietà

| Proprietà | Predefinito | Che cos'è |
|---|---|---|
| `value` | `""` | Il testo nella riga (un alias di `entry.value`). |
| `label_text` | `""` | La didascalia, con un solo tratto `~A~`. |
| `label_width` | `12` | Le colonne che la didascalia occupa prima che cominci la riga. |
| `history_id` | `""` | La cronologia in cui la riga memorizza; darne il nome mostra il pulsante `▐↓▌`, che occupa tre colonne. |
| `choices` | `[]` | Un elenco fisso che il pulsante apre al posto di una cronologia. |
| `key` | `""` | Ciò che il campo modifica, per nome, per una pagina che riempie e raccoglie i suoi campi. |

Le sue parti hanno degli id: `caption` (il `Label`), `entry` (l'`InputLine`) e `history` (il pulsante).

## Tasti

| Tasto | Cosa fa |
|---|---|
| Alt+lettera | Porta la tastiera nella riga; la lettera è quella che la didascalia segna |
| Down | Apre la cronologia o le scelte |

Ogni altro tasto è quello dell'[InputLine](input-line.md).

## Vedi anche

- [`Field` nel riferimento della libreria](../../../reference/navml/widgets/dialog/field/field.md#field)
- [InputLine](input-line.md), [Label](label.md), [HistoryList](history-list.md), [MaskedField](masked-field.md)
- [Finestre di dialogo e controlli](../09-dialogs-and-controls.md)
