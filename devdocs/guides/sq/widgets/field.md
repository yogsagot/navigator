<!-- source: 42c4982f6bf9 -->
# Field

Një titull dhe rreshti që ai emërton, njëri pranë tjetrit, me një buton opsional `▐↓▌` që hap poshtë rreshtat e
shtypur më parë: një [Label](label.md), një [InputLine](input-line.md) dhe një buton [History](history-list.md) në
një rresht. Mënyra si pyesin shumica e kutive të dialogut për një rresht teksti.

![Dy fusha në një kuti dialogu, e para me buton historiku](../../en/widgets/shots/field.svg)

## Në shënjim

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

Një fushë është një rresht e lartë; mos shkruani `height: 1`. Rreshtat e shtypur në fushat me të njëjtin `history_id`
u ofrohen të gjithave; OK e regjistron rreshtin, Anulo jo.

## Në Python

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

`value` arrin te rreshti brenda (`field.entry.value`) në të dy drejtimet; lexojeni nga `accept()`.

## Vetitë

| Vetia | Parazgjedhja | Çfarë është |
|---|---|---|
| `value` | `""` | Teksti në rresht (pseudonim i `entry.value`). |
| `label_text` | `""` | Titulli, me një varg `~A~`. |
| `label_width` | `12` | Kolonat që zë titulli para se të fillojë rreshti. |
| `history_id` | `""` | Historiku ku rreshti mban mend; emërtimi i një të tilli shfaq butonin `▐↓▌`, që zë tri kolona. |
| `choices` | `[]` | Një listë e fiksuar që butoni hap poshtë në vend të historikut. |
| `key` | `""` | Çfarë redakton fusha, sipas emrit, për një faqe që u jep vlerat fillestare fushave të saj dhe i mbledh ato. |

Pjesët e saj kanë id: `caption` (`Label`), `entry` (`InputLine`) dhe `history` (butoni).

## Tastet

| Tasti | Çfarë bën |
|---|---|
| Alt+shkronja | E çon tastierën në rresht; shkronja është ajo që shënon titulli |
| Down | Hap poshtë historikun ose zgjedhjet |

Çdo tast tjetër është i [InputLine](input-line.md)-it.

## Shihni edhe

- [`Field` në referencën e bibliotekës](../../../reference/navml/widgets/dialog/field/field.md#field)
- [InputLine](input-line.md), [Label](label.md), [HistoryList](history-list.md), [MaskedField](masked-field.md)
- [Kutitë e dialogut dhe kontrollet](../09-dialogs-and-controls.md)
