<!-- source: 42c4982f6bf9 -->
# Field

Paraksts un rinda, ko tas nosauc, blakus viens otram, ar neobligātu pogu `▐↓▌`, kas nolaiž iepriekš ierakstītās
rindas: [Label](label.md), [InputLine](input-line.md) un [History](history-list.md) poga vienā rindā. Veids, kādā
lielākā daļa dialogu prasa vienu teksta rindu.

![Divi lauki dialogā, pirmais ar vēstures pogu](../../en/widgets/shots/field.svg)

## Iezīmēšanā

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

Lauks ir vienu rindu augsts; nerakstiet `height: 1`. Rindas, kas ierakstītas laukos ar vienu `history_id`, piedāvā
visi tie; OK rindu ieraksta, Atcelt ne.

## Python kodā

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

`value` sasniedz rindu iekšpusē (`field.entry.value`) abos virzienos; nolasiet to no `accept()`.

## Īpašības

| Īpašība | Noklusējums | Kas tā ir |
|---|---|---|
| `value` | `""` | Teksts rindā (`entry.value` aizstājvārds). |
| `label_text` | `""` | Paraksts ar vienu `~A~` posmu. |
| `label_width` | `12` | Kolonnas, ko aizņem paraksts, pirms sākas rinda. |
| `history_id` | `""` | Vēsture, kurā rinda atceras; tās nosaukšana parāda pogu `▐↓▌`, kas aizņem trīs kolonnas. |
| `choices` | `[]` | Fiksēts saraksts, ko poga nolaiž vēstures vietā. |
| `key` | `""` | Ko lauks rediģē, pēc nosaukuma, lapai, kas iestata un savāc savus laukus. |

Tā daļām ir id: `caption` (`Label`), `entry` (`InputLine`) un `history` (poga).

## Taustiņi

| Taustiņš | Ko tas dara |
|---|---|
| Alt+burts | Novieto tastatūru rindā; burts ir tas, ko iezīmē paraksts |
| Down | Nolaiž vēsturi vai izvēles |

Visi pārējie taustiņi ir [InputLine](input-line.md) taustiņi.

## Skatīt arī

- [`Field` bibliotēkas rokasgrāmatā](../../../reference/navml/widgets/dialog/field/field.md#field)
- [InputLine](input-line.md), [Label](label.md), [HistoryList](history-list.md), [MaskedField](masked-field.md)
- [Dialogi un vadīklas](../09-dialogs-and-controls.md)
