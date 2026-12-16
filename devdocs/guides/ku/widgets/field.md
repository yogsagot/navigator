<!-- source: 42c4982f6bf9 -->
# Field

Sernavek û rêza ku ew nav dike, kêlek bi kêlek, bi bişkojkeke `▐↓▌` ya bijarte ku rêzên berê nivîsandî dadixe: [Label](label.md)-ek, [InputLine](input-line.md)-ek û bişkojkeke [History](history-list.md) di rêzekê de. Awayê ku piraniya diyaloguan rêzeke nivîsê dipirsin.

![Du qad di diyalogekê de, ya yekem bi bişkojkeke dîrokê](../../en/widgets/shots/field.svg)

## Di nîşankirinê de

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

Qadek yek rêz bilind e; `height: 1` nenivîse. Rêzên ku di qadên bi heman `history_id` de hatine nivîsandin, ji aliyê hemûyan ve têne pêşkêş kirin; OK rêzê tomar dike, Cancel nake.

## Di Python-ê de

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

`value` bi her du alîyan digihêje rêza di hundir de (`field.entry.value`); wê ji `accept()`-ê bixwîne.

## Taybetmendî

| Taybetmendî | Pêşdanasîn | Çi ye |
|---|---|---|
| `value` | `""` | Nivîsa di rêzê de (nasnaveke `entry.value`). |
| `label_text` | `""` | Sernav, bi yek beşa `~A~`. |
| `label_width` | `12` | Stûnên ku sernav digire berî ku rêz dest pê bike. |
| `history_id` | `""` | Dîroka ku rêz tê de bi bîr tîne; navkirina yekê bişkojka `▐↓▌` nîşan dide, ku sê stûnan digire. |
| `choices` | `[]` | Lîsteyeke sabît ku bişkojk li şûna dîrokekê dadixe. |
| `key` | `""` | Qad bi navê çi diguherîne, ji bo rûpelekê ku qadên xwe bi cih dike û berhev dike. |

Beşên wê id hene: `caption` (`Label`), `entry` (`InputLine`) û `history` (bişkojk).

## Bişkojk

| Bişkojk | Çi dike |
|---|---|
| Alt+tîp | Klavyeyê dixe rêzê, tîp ew e ku sernav nîşan dike |
| Down | Dîrokê an hilbijartinan dadixe |

Hemû bişkojkên din yên [InputLine](input-line.md)-ê ne.

## Binêre jî

- [`Field` di referansa pirtûkxaneyê de](../../../reference/navml/widgets/dialog/field/field.md#field)
- [InputLine](input-line.md), [Label](label.md), [HistoryList](history-list.md), [MaskedField](masked-field.md)
- [Diyalog û kontrol](../09-dialogs-and-controls.md)
