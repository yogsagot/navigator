<!-- source: 42c4982f6bf9 -->
# Field

Un rótulo e a liña que nomea, un ao lado da outra, cun botón `▐↓▌` opcional que desprega as liñas tecleadas antes:
un [Label](label.md), unha [InputLine](input-line.md) e un botón [History](history-list.md) nunha fila. O xeito en
que a maioría das caixas de diálogo piden unha liña de texto.

![Dous campos nunha caixa de diálogo, o primeiro cun botón de historial](../../en/widgets/shots/field.svg)

## En marcado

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

Un campo ten unha fila de alto; non escriba `height: 1`. As liñas tecleadas en campos cun mesmo `history_id`
ofrécenas todos eles; OK garda a liña, Cancelar non.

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

`value` chega á liña de dentro (`field.entry.value`) nos dous sentidos; léao desde `accept()`.

## Propiedades

| Propiedade | Por defecto | Que é |
|---|---|---|
| `value` | `""` | O texto da liña (un alias de `entry.value`). |
| `label_text` | `""` | O rótulo, cun tramo `~A~`. |
| `label_width` | `12` | As columnas que ocupa o rótulo antes de que comece a liña. |
| `history_id` | `""` | O historial no que a liña garda o tecleado; nomear un mostra o botón `▐↓▌`, que ocupa tres columnas. |
| `choices` | `[]` | Unha lista fixa que o botón desprega no lugar dun historial. |
| `key` | `""` | O que edita o campo, por nome, para unha páxina que inicializa e recolle os seus campos. |

As súas partes teñen ids: `caption` (o `Label`), `entry` (a `InputLine`) e `history` (o botón).

## Teclas

| Tecla | Que fai |
|---|---|
| Alt+letra | Pon o teclado na liña; a letra é a que marca o rótulo |
| Down | Desprega o historial ou as opcións |

Todas as demais teclas son as da [InputLine](input-line.md).

## Vexa tamén

- [`Field` na referencia da biblioteca](../../../reference/navml/widgets/dialog/field/field.md#field)
- [InputLine](input-line.md), [Label](label.md), [HistoryList](history-list.md), [MaskedField](masked-field.md)
- [Caixas de diálogo e controis](../09-dialogs-and-controls.md)
