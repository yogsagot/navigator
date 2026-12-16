<!-- source: 42c4982f6bf9 -->
# Field

Ýazgy we onuň atlandyrýan setiri ýanaşyk, öň ýazylan setirleri aşak açýan islege bagly `▐↓▌` düwmesi bilen: bir hatarda [Label](label.md), [InputLine](input-line.md) we [History](history-list.md) düwmesi. Dialog penjireleriniň köpüsi bir setir teksti şeýle soraýar.

![Dialog penjiresinde iki meýdan, birinjisi taryh düwmesi bilen](../../en/widgets/shots/field.svg)

## Belgilemede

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

Meýdan bir setir beýiklikde bolýar; `height: 1` ýazmaň. Bir `history_id`-li meýdanlara ýazylan setirler olaryň hemmesinde hödürlenýär; OK setiri ýazga alýar, Cancel almaýar.

## Python-da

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

`value` içindäki setire (`field.entry.value`) iki tarapa-da ýetýär; ony `accept()`-den okaň.

## Häsiýetler

| Häsiýet | Adaty baha | Näme |
|---|---|---|
| `value` | `""` | Setirdäki tekst (`entry.value`-nyň lakamy). |
| `label_text` | `""` | Bir `~A~` bölekli ýazgy. |
| `label_width` | `12` | Setir başlamazdan öň ýazgynyň eýeleýän sütünleri. |
| `history_id` | `""` | Setiriň ýatda saklaýan taryhy; ony atlandyrmak üç sütün eýeleýän `▐↓▌` düwmesini görkezýär. |
| `choices` | `[]` | Düwmäniň taryhyň ýerine aşak açýan üýtgemeýän sanawy. |
| `key` | `""` | Öz meýdanlaryna başlangyç baha berýän we olary ýygnaýan sahypa üçin meýdanyň ady boýunça redaktirleýän zady. |

Onuň bölekleriniň id-leri bar: `caption` (`Label`), `entry` (`InputLine`) we `history` (düwme).

## Düwmeler

| Düwme | Näme edýär |
|---|---|
| Alt+harp | Klawiaturany setire geçirýär; harp ýazgynyň belleýän harpydyr |
| Down | Taryhy ýa-da saýlawlary aşak açýar |

Beýleki düwmeleriň hemmesi [InputLine](input-line.md)-yňkydyr.

## Şeýle hem serediň

- [`Field` kitaphana salgylanmasynda](../../../reference/navml/widgets/dialog/field/field.md#field)
- [InputLine](input-line.md), [Label](label.md), [HistoryList](history-list.md), [MaskedField](masked-field.md)
- [Dialog penjireleri we dolandyryş elementleri](../09-dialogs-and-controls.md)
