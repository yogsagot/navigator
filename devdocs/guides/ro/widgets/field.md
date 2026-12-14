<!-- source: 42c4982f6bf9 -->
# Field

Un titlu și linia pe care o numește, una lângă alta, cu un buton `▐↓▌` opțional, care desfășoară liniile tastate
înainte: un [Label](label.md), un [InputLine](input-line.md) și un buton [History](history-list.md) pe un rând.
Felul în care cele mai multe casete de dialog cer o linie de text.

![Două câmpuri într-o casetă de dialog, primul cu un buton de istoric](../../en/widgets/shots/field.svg)

## În marcaj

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

Un câmp are un rând înălțime; nu scrieți `height: 1`. Liniile tastate în câmpurile cu același `history_id` sunt
oferite de toate acestea; OK înregistrează linia, Cancel nu.

## În Python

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

`value` ajunge la linia din interior (`field.entry.value`) în ambele sensuri; citiți-o din `accept()`.

## Proprietăți

| Proprietate | Implicit | Ce este |
|---|---|---|
| `value` | `""` | Textul din linie (un alias pentru `entry.value`). |
| `label_text` | `""` | Titlul, cu o singură secvență `~A~`. |
| `label_width` | `12` | Coloanele pe care le ocupă titlul înainte de începutul liniei. |
| `history_id` | `""` | Istoricul în care linia își memorează valorile; numirea unuia afișează butonul `▐↓▌`, care ocupă trei coloane. |
| `choices` | `[]` | O listă fixă pe care butonul o desfășoară în locul unui istoric. |
| `key` | `""` | Ce editează câmpul, după nume, pentru o pagină care dă valori inițiale câmpurilor sale și le colectează. |

Părțile sale au id-uri: `caption` (`Label`), `entry` (`InputLine`) și `history` (butonul).

## Taste

| Tastă | Ce face |
|---|---|
| Alt+literă | Mută tastatura în linie; litera este cea pe care o marchează titlul |
| Down | Desfășoară istoricul sau opțiunile |

Toate celelalte taste sunt ale lui [InputLine](input-line.md).

## Vedeți și

- [`Field` în referința bibliotecii](../../../reference/navml/widgets/dialog/field/field.md#field)
- [InputLine](input-line.md), [Label](label.md), [HistoryList](history-list.md), [MaskedField](masked-field.md)
- [Casete de dialog și controale](../09-dialogs-and-controls.md)
