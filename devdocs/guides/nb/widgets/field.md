<!-- source: 42c4982f6bf9 -->
# Field

En tekst og linjen den navngir, side ved side, med en valgfri `▐↓▌`-knapp som folder ut linjene som er skrevet før:
en [Label](label.md), en [InputLine](input-line.md) og en [History](history-list.md)-knapp på en rad. Slik ber de
fleste dialogbokser om én tekstlinje.

![To felt i en dialogboks, det første med en historikknapp](../../en/widgets/shots/field.svg)

## I markering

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

Et felt er én rad høyt; ikke skriv `height: 1`. Linjer skrevet inn i felt med samme `history_id` tilbys av alle; OK
lagrer linjen, Cancel gjør det ikke.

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

`value` når linjen inni (`field.entry.value`) begge veier; les den fra `accept()`.

## Egenskaper

| Egenskap | Standard | Hva den er |
|---|---|---|
| `value` | `""` | Teksten i linjen (et alias for `entry.value`). |
| `label_text` | `""` | Teksten, med én `~A~`-markering. |
| `label_width` | `12` | Kolonnene teksten tar før linjen begynner. |
| `history_id` | `""` | Historikken linjen husker i; å navngi en viser `▐↓▌`-knappen, som tar tre kolonner. |
| `choices` | `[]` | En fast liste knappen folder ut i stedet for en historikk. |
| `key` | `""` | Det feltet redigerer, ved navn, for en side som gir feltene sine startverdier og samler dem inn. |

Delene har id-er: `caption` (`Label`), `entry` (`InputLine`) og `history` (knappen).

## Taster

| Tast | Hva den gjør |
|---|---|
| Alt+bokstav | Setter tastaturet i linjen, når bokstaven er den teksten markerer |
| Down | Folder ut historikken eller valgene |

Alle andre taster er [InputLine](input-line.md) sine.

## Se også

- [`Field` i bibliotekreferansen](../../../reference/navml/widgets/dialog/field/field.md#field)
- [InputLine](input-line.md), [Label](label.md), [HistoryList](history-list.md), [MaskedField](masked-field.md)
- [Dialogbokser og kontroller](../09-dialogs-and-controls.md)
