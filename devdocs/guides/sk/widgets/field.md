<!-- source: 42c4982f6bf9 -->
# Field

Popis a riadok, ktorý pomenúva, vedľa seba, s voliteľným tlačidlom `▐↓▌`, ktoré rozbalí riadky zadané predtým:
[Label](label.md), [InputLine](input-line.md) a tlačidlo [History](history-list.md) v rade. Takto sa väčšina
dialógových okien pýta na jeden riadok textu.

![Dve polia v dialógovom okne, prvé s tlačidlom histórie](../../en/widgets/shots/field.svg)

## V značkovaní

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

Pole je vysoké jeden riadok; nepíšte `height: 1`. Riadky zadané do polí s rovnakým `history_id` ponúkajú všetky
z nich; OK riadok zaznamená, Zrušiť nie.

## V Pythone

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

`value` siaha na riadok vo vnútri (`field.entry.value`) oboma smermi; čítajte ho v `accept()`.

## Vlastnosti

| Vlastnosť | Predvolená hodnota | Čo to je |
|---|---|---|
| `value` | `""` | Text v riadku (alias pre `entry.value`). |
| `label_text` | `""` | Popis s jedným úsekom `~A~`. |
| `label_width` | `12` | Stĺpce, ktoré zaberie popis, kým začne riadok. |
| `history_id` | `""` | História, do ktorej si riadok pamätá; ak je pomenovaná, zobrazí sa tlačidlo `▐↓▌`, ktoré zaberie tri stĺpce. |
| `choices` | `[]` | Pevný zoznam, ktorý tlačidlo rozbalí namiesto histórie. |
| `key` | `""` | Čo pole upravuje, podľa názvu, pre stránku, ktorá svoje polia naplní a zozbiera. |

Jeho časti majú identifikátory: `caption` (`Label`), `entry` (`InputLine`) a `history` (tlačidlo).

## Klávesy

| Kláves | Čo robí |
|---|---|
| Alt+písmeno | Presunie klávesnicu do riadka; písmeno je to, ktoré označuje popis |
| Down | Rozbalí históriu alebo voľby |

Všetky ostatné klávesy patria [InputLine](input-line.md).

## Pozri tiež

- [`Field` v referenčnej príručke knižnice](../../../reference/navml/widgets/dialog/field/field.md#field)
- [InputLine](input-line.md), [Label](label.md), [HistoryList](history-list.md), [MaskedField](masked-field.md)
- [Dialógové okná a ovládacie prvky](../09-dialogs-and-controls.md)
