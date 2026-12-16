<!-- source: 42c4982f6bf9 -->
# Field

Etiketa bat eta hark izendatzen duen lerroa, bata bestearen ondoan, aurretik idatzitako lerroak zabaltzen dituen
`▐↓▌` botoi hautazko batekin: [Label](label.md) bat, [InputLine](input-line.md) bat eta [History](history-list.md)
botoi bat errenkada batean. Elkarrizketa-koadro gehienek testu-lerro bat eskatzeko duten modua.

![Bi eremu elkarrizketa-koadro batean, lehenak historia-botoi bat duela](../../en/widgets/shots/field.svg)

## Markaketan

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

Eremu batek errenkada bateko altuera du; ez idatzi `height: 1`. `history_id` bereko eremuetan idatzitako lerroak
guztiek eskaintzen dituzte; OK botoiak lerroa gordetzen du, Utzi botoiak ez.

## Pythonen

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

`value` propietateak barruko lerrora iristen da (`field.entry.value`) bi noranzkoetan; irakurri `accept()` metodotik.

## Propietateak

| Propietatea | Lehenetsia | Zer den |
|---|---|---|
| `value` | `""` | Lerroko testua (`entry.value` propietatearen aliasa). |
| `label_text` | `""` | Etiketa, `~A~` zati batekin. |
| `label_width` | `12` | Etiketak lerroa hasi aurretik hartzen dituen zutabeak. |
| `history_id` | `""` | Lerroak gogoratzen duen historia; bat izendatzeak `▐↓▌` botoia erakusten du, hiru zutabe hartzen dituena. |
| `choices` | `[]` | Botoiak historia baten ordez zabaltzen duen zerrenda finkoa. |
| `key` | `""` | Eremuak zer editatzen duen, izenez, bere eremuei hasierako balioak eman eta haiek biltzen dituen orri baterako. |

Haren zatiek id-ak dituzte: `caption` (`Label` widgeta), `entry` (`InputLine` widgeta) eta `history` (botoia).

## Teklak

| Tekla | Zer egiten duen |
|---|---|
| Alt+letra | Teklatua lerroan jartzen du; letra etiketak markatzen duena da |
| Down | Historia edo aukerak zabaltzen ditu |

Gainerako tekla guztiak [InputLine](input-line.md) widgetarenak dira.

## Ikusi hauek ere

- [`Field` liburutegiaren erreferentzian](../../../reference/navml/widgets/dialog/field/field.md#field)
- [InputLine](input-line.md), [Label](label.md), [HistoryList](history-list.md), [MaskedField](masked-field.md)
- [Elkarrizketa-koadroak eta kontrolak](../09-dialogs-and-controls.md)
