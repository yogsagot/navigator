<!-- source: 42c4982f6bf9 -->
# Field

En rubrik och raden den namnger, sida vid sida, med en valfri knapp `▐↓▌` som fäller ut raderna som skrivits
tidigare: en [Label](label.md), en [InputLine](input-line.md) och en [History](history-list.md)-knapp i en rad. Så
frågar de flesta dialogrutor efter en textrad.

![Två fält i en dialogruta, det första med en historikknapp](../../en/widgets/shots/field.svg)

## I märkspråket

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

Ett fält är en rad högt; skriv inte `height: 1`. Rader som skrivs i fält med samma `history_id` erbjuds av alla
dessa fält; OK sparar raden, Cancel gör det inte.

## I Python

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

`value` når raden inuti (`field.entry.value`) åt båda hållen; läs det i `accept()`.

## Egenskaper

| Egenskap | Standard | Vad det är |
|---|---|---|
| `value` | `""` | Texten i raden (ett alias för `entry.value`). |
| `label_text` | `""` | Rubriken, med en `~A~`-sekvens. |
| `label_width` | `12` | Kolumnerna rubriken tar innan raden börjar. |
| `history_id` | `""` | Historiken som raden sparas i; anges en visas knappen `▐↓▌`, som tar tre kolumner. |
| `choices` | `[]` | En fast lista som knappen fäller ut i stället för en historik. |
| `key` | `""` | Vad fältet redigerar, efter namn, för en sida som ger sina fält startvärden och samlar in dem. |

Dess delar har id:n: `caption` (`Label`), `entry` (`InputLine`) och `history` (knappen).

## Tangenter

| Tangent | Vad den gör |
|---|---|
| Alt+bokstav | Flyttar tangentbordet till raden; bokstaven är den som rubriken markerar |
| Down | Fäller ut historiken eller valen |

Alla andra tangenter hör till [InputLine](input-line.md).

## Se även

- [`Field` i biblioteksreferensen](../../../reference/navml/widgets/dialog/field/field.md#field)
- [InputLine](input-line.md), [Label](label.md), [HistoryList](history-list.md), [MaskedField](masked-field.md)
- [Dialogrutor och kontroller](../09-dialogs-and-controls.md)
