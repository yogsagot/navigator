<!-- source: 42c4982f6bf9 -->
# Field

Yfirskrift og línan sem hún nefnir, hlið við hlið, með valfrjálsum hnappi `▐↓▌` sem fellir niður línurnar sem áður voru slegnar inn: [Label](label.md), [InputLine](input-line.md) og [History](history-list.md)-hnappur í röð. Leiðin sem flestir svargluggar nota til að biðja um eina textalínu.

![Tveir reitir í svarglugga, sá fyrri með ferilshnappi](../../en/widgets/shots/field.svg)

## Í ívafi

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

Reitur er ein lína á hæð; skrifaðu ekki `height: 1`. Línur sem slegnar eru inn í reiti með sama `history_id` bjóðast í þeim öllum; OK skráir línuna, Hætta við gerir það ekki.

## Í Python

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

`value` nær í línuna innan í (`field.entry.value`) í báðar áttir; lestu það í `accept()`.

## Eiginleikar

| Eiginleiki | Sjálfgefið | Hvað hann er |
|---|---|---|
| `value` | `""` | Textinn í línunni (samnefni fyrir `entry.value`). |
| `label_text` | `""` | Yfirskriftin, með einni `~A~`-runu. |
| `label_width` | `12` | Dálkarnir sem yfirskriftin tekur áður en línan byrjar. |
| `history_id` | `""` | Ferillinn sem línan man inn í; sé hann nefndur birtist hnappurinn `▐↓▌`, sem tekur þrjá dálka. |
| `choices` | `[]` | Fastur listi sem hnappurinn fellir niður í stað ferils. |
| `key` | `""` | Það sem reiturinn breytir, eftir nafni, fyrir síðu sem gefur reitum sínum upphafsgildi og safnar þeim saman. |

Hlutar hans hafa auðkenni: `caption` (`Label`), `entry` (`InputLine`) og `history` (hnappurinn).

## Lyklar

| Lykill | Hvað hann gerir |
|---|---|
| Alt+stafur | Setur lyklaborðið í línuna; stafurinn er sá sem yfirskriftin merkir |
| Down | Fellir niður ferilinn eða kostina |

Allir aðrir lyklar tilheyra [InputLine](input-line.md).

## Sjá einnig

- [`Field` í uppflettiriti forritasafns](../../../reference/navml/widgets/dialog/field/field.md#field)
- [InputLine](input-line.md), [Label](label.md), [HistoryList](history-list.md), [MaskedField](masked-field.md)
- [Svargluggar og stýringar](../09-dialogs-and-controls.md)
