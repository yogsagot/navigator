<!-- source: 42c4982f6bf9 -->
# Field

Eine Beschriftung und die Zeile, die sie benennt, nebeneinander, mit einer optionalen Schaltfläche `▐↓▌`, die die
zuvor eingegebenen Zeilen aufklappt: ein [Label](label.md), eine [InputLine](input-line.md) und eine
[History](history-list.md)-Schaltfläche in einer Reihe. So fragen die meisten Dialoge nach einer Textzeile.

![Zwei Felder in einem Dialog, das erste mit einer Verlaufsschaltfläche](../../en/widgets/shots/field.svg)

## In Markup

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

Ein Feld ist eine Zeile hoch; schreiben Sie nicht `height: 1`. Zeilen, die in Felder mit derselben `history_id`
eingegeben wurden, bieten alle diese Felder an; OK speichert die Zeile, Abbrechen nicht.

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

`value` erreicht die Zeile darin (`field.entry.value`) in beide Richtungen; lesen Sie es in `accept()`.

## Eigenschaften

| Eigenschaft | Standard | Bedeutung |
|---|---|---|
| `value` | `""` | Der Text in der Zeile (ein Alias für `entry.value`). |
| `label_text` | `""` | Die Beschriftung, mit einem `~A~`-Abschnitt. |
| `label_width` | `12` | Die Spalten, die die Beschriftung einnimmt, bevor die Zeile beginnt. |
| `history_id` | `""` | Der Verlauf, in den sich die Zeile merkt; wird einer genannt, erscheint die Schaltfläche `▐↓▌`, die drei Spalten einnimmt. |
| `choices` | `[]` | Eine feste Liste, die die Schaltfläche statt eines Verlaufs aufklappt. |
| `key` | `""` | Was das Feld bearbeitet, nach Namen, für eine Seite, die ihre Felder vorbelegt und einsammelt. |

Seine Teile haben ids: `caption` (das `Label`), `entry` (die `InputLine`) und `history` (die Schaltfläche).

## Tasten

| Taste | Wirkung |
|---|---|
| Alt+Buchstabe | Bringt die Tastatur in die Zeile; der Buchstabe ist der, den die Beschriftung markiert |
| Down | Klappt den Verlauf oder die Auswahl auf |

Alle anderen Tasten gehören der [InputLine](input-line.md).

## Siehe auch

- [`Field` in der Bibliotheksreferenz](../../../reference/navml/widgets/dialog/field/field.md#field)
- [InputLine](input-line.md), [Label](label.md), [HistoryList](history-list.md), [MaskedField](masked-field.md)
- [Dialoge und Steuerelemente](../09-dialogs-and-controls.md)
