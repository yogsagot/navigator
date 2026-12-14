<!-- source: 42c4982f6bf9 -->
# Field

Popisek a řádek, který pojmenovává, vedle sebe, s volitelným tlačítkem `▐↓▌`, které rozbalí dříve napsané řádky:
[Label](label.md), [InputLine](input-line.md) a tlačítko [History](history-list.md) v řadě. Takto se většina
dialogových oken ptá na jeden řádek textu.

![Dvě pole v dialogovém okně, první s tlačítkem historie](../../en/widgets/shots/field.svg)

## Ve značkování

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

Pole je vysoké jeden řádek; nepište `height: 1`. Řádky napsané do polí se stejným `history_id` nabízejí všechna
z nich; OK řádek zaznamená, Cancel ne.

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

`value` sahá oběma směry na řádek uvnitř (`field.entry.value`); čtěte ji v `accept()`.

## Vlastnosti

| Vlastnost | Výchozí | Co to je |
|---|---|---|
| `value` | `""` | Text v řádku (alias `entry.value`). |
| `label_text` | `""` | Popisek s jedním úsekem `~A~`. |
| `label_width` | `12` | Sloupce, které zabere popisek, než začne řádek. |
| `history_id` | `""` | Historie, do které si řádek pamatuje; když ji pojmenujete, zobrazí se tlačítko `▐↓▌`, které zabere tři sloupce. |
| `choices` | `[]` | Pevný seznam, který tlačítko rozbalí místo historie. |
| `key` | `""` | Co pole upravuje, podle jména, pro stránku, která svá pole naplní a zase posbírá. |

Jeho části mají id: `caption` (`Label`), `entry` (`InputLine`) a `history` (tlačítko).

## Klávesy

| Klávesa | Co dělá |
|---|---|
| Alt+písmeno | Přesune klávesnici do řádku; písmeno je to, které označuje popisek |
| Down | Rozbalí historii nebo volby |

Všechny ostatní klávesy patří [InputLine](input-line.md).

## Viz také

- [`Field` v referenční příručce knihovny](../../../reference/navml/widgets/dialog/field/field.md#field)
- [InputLine](input-line.md), [Label](label.md), [HistoryList](history-list.md), [MaskedField](masked-field.md)
- [Dialogová okna a ovládací prvky](../09-dialogs-and-controls.md)
