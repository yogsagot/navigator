<!-- source: 42c4982f6bf9 -->
# Field

Een opschrift en de regel die het benoemt, naast elkaar, met een optionele knop `▐↓▌` die de eerder getypte regels
openklapt: een [Label](label.md), een [InputLine](input-line.md) en een [History](history-list.md)-knop op een rij. De
manier waarop de meeste dialoogvensters om één regel tekst vragen.

![Twee velden in een dialoogvenster, het eerste met een geschiedenisknop](../../en/widgets/shots/field.svg)

## In opmaak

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

Een veld is één rij hoog; schrijf geen `height: 1`. Regels die getypt zijn in velden met dezelfde `history_id` worden
door al die velden aangeboden; OK legt de regel vast, Cancel niet.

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

`value` bereikt de regel binnenin (`field.entry.value`) in beide richtingen; lees hem uit in `accept()`.

## Eigenschappen

| Eigenschap | Standaard | Wat het is |
|---|---|---|
| `value` | `""` | De tekst in de regel (een alias van `entry.value`). |
| `label_text` | `""` | Het opschrift, met één `~A~`-reeks. |
| `label_width` | `12` | De kolommen die het opschrift inneemt voordat de regel begint. |
| `history_id` | `""` | De geschiedenis waarin de regel onthoudt; een naam opgeven toont de knop `▐↓▌`, die drie kolommen inneemt. |
| `choices` | `[]` | Een vaste lijst die de knop openklapt in plaats van een geschiedenis. |
| `key` | `""` | Wat het veld bewerkt, bij naam, voor een pagina die haar velden vult en uitleest. |

Zijn delen hebben id's: `caption` (het `Label`), `entry` (de `InputLine`) en `history` (de knop).

## Toetsen

| Toets | Wat het doet |
|---|---|
| Alt+letter | Zet het toetsenbord in de regel; de letter is die welke het opschrift markeert |
| Down | Klapt de geschiedenis of de keuzes open |

Elke andere toets is die van de [InputLine](input-line.md).

## Zie ook

- [`Field` in de bibliotheekreferentie](../../../reference/navml/widgets/dialog/field/field.md#field)
- [InputLine](input-line.md), [Label](label.md), [HistoryList](history-list.md), [MaskedField](masked-field.md)
- [Dialoogvensters en besturingselementen](../09-dialogs-and-controls.md)
