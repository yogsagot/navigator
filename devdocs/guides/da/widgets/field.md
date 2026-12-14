<!-- source: 42c4982f6bf9 -->
# Field

En tekst og den linje, den navngiver, side om side, med en valgfri knap `▐↓▌`, der folder de tidligere indtastede
linjer ud: en [Label](label.md), en [InputLine](input-line.md) og en [History](history-list.md)-knap på en række. Den
måde, de fleste dialogbokse beder om én linje tekst på.

![To felter i en dialogboks, det første med en historikknap](../../en/widgets/shots/field.svg)

## I markup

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

Et felt er én række højt; skriv ikke `height: 1`. Linjer, der er indtastet i felter med samme `history_id`, tilbydes
af dem alle; OK gemmer linjen, Cancel gør ikke.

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

`value` når linjen indeni (`field.entry.value`) begge veje; læs den fra `accept()`.

## Egenskaber

| Egenskab | Standard | Hvad den er |
|---|---|---|
| `value` | `""` | Teksten i linjen (et alias for `entry.value`). |
| `label_text` | `""` | Teksten, med ét `~A~`-afsnit. |
| `label_width` | `12` | De kolonner, teksten optager, før linjen begynder. |
| `history_id` | `""` | Den historik, linjen husker i; når en er angivet, vises knappen `▐↓▌`, som optager tre kolonner. |
| `choices` | `[]` | En fast liste, som knappen folder ud i stedet for en historik. |
| `key` | `""` | Hvad feltet redigerer, ved navn, til en side, der sætter og indsamler sine felters værdier. |

Dens dele har id'er: `caption` (`Label`), `entry` (`InputLine`) og `history` (knappen).

## Taster

| Tast | Hvad den gør |
|---|---|
| Alt+bogstav | Sætter tastaturet i linjen; bogstavet er det, teksten markerer |
| Down | Folder historikken eller valgene ud |

Alle andre taster er [InputLine](input-line.md)'s.

## Se også

- [`Field` i biblioteksreferencen](../../../reference/navml/widgets/dialog/field/field.md#field)
- [InputLine](input-line.md), [Label](label.md), [HistoryList](history-list.md), [MaskedField](masked-field.md)
- [Dialogbokse og kontrolelementer](../09-dialogs-and-controls.md)
