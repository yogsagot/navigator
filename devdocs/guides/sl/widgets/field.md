<!-- source: 42c4982f6bf9 -->
# Field

Napis in vrstica, ki jo poimenuje, drug ob drugem, z neobveznim gumbom `▐↓▌`, ki spusti prej vnesene vrstice:
[Label](label.md), [InputLine](input-line.md) in gumb [History](history-list.md) v eni vrsti. Tako večina
pogovornih oken vpraša za eno vrstico besedila.

![Dve polji v pogovornem oknu, prvo z gumbom zgodovine](../../en/widgets/shots/field.svg)

## V oznakah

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

Polje je visoko eno vrstico; ne pišite `height: 1`. Vrstice, vnesene v polja z istim `history_id`, ponujajo vsa ta
polja; OK vrstico zapiše, Cancel ne.

## V Pythonu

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

`value` seže do vrstice v notranjosti (`field.entry.value`) v obe smeri; preberite ga v `accept()`.

## Lastnosti

| Lastnost | Privzeto | Kaj je |
|---|---|---|
| `value` | `""` | Besedilo v vrstici (vzdevek za `entry.value`). |
| `label_text` | `""` | Napis z enim odsekom `~A~`. |
| `label_width` | `12` | Stolpci, ki jih zavzame napis, preden se začne vrstica. |
| `history_id` | `""` | Zgodovina, v katero si vrstica zapomni; če jo poimenujete, se prikaže gumb `▐↓▌`, ki zavzame tri stolpce. |
| `choices` | `[]` | Stalen seznam, ki ga gumb spusti namesto zgodovine. |
| `key` | `""` | Kaj polje ureja, po imenu, za stran, ki svojim poljem da začetne vrednosti in jih pobere. |

Njegovi deli imajo id-je: `caption` (`Label`), `entry` (`InputLine`) in `history` (gumb).

## Tipke

| Tipka | Kaj naredi |
|---|---|
| Alt+črka | Postavi tipkovnico v vrstico; črka je tista, ki jo označi napis |
| Down | Spusti zgodovino ali izbire |

Vse druge tipke so tipke [InputLine](input-line.md).

## Glejte tudi

- [`Field` v referenčnem priročniku knjižnice](../../../reference/navml/widgets/dialog/field/field.md#field)
- [InputLine](input-line.md), [Label](label.md), [HistoryList](history-list.md), [MaskedField](masked-field.md)
- [Pogovorna okna in kontrolniki](../09-dialogs-and-controls.md)
