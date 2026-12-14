<!-- source: 42c4982f6bf9 -->
# Field

Pealdis ja rida, mida see nimetab, kõrvuti, ning soovi korral nupp `▐↓▌`, mis avab varem sisestatud read:
[Label](label.md), [InputLine](input-line.md) ja [History](history-list.md) nupp ühes reas. Nii küsib enamik
dialoogiaknaid üht tekstirida.

![Kaks välja dialoogiaknas, esimesel ajaloo nupp](../../en/widgets/shots/field.svg)

## Märgistuses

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

Väli on ühe rea kõrgune; ärge kirjutage `height: 1`. Read, mis on sisestatud sama `history_id`-ga väljadele,
pakuvad kõik need väljad; OK salvestab rea, Loobu mitte.

## Pythonis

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

`value` ulatub sees olevani (`field.entry.value`) mõlemas suunas; lugege seda meetodis `accept()`.

## Omadused

| Omadus | Vaikimisi | Mis see on |
|---|---|---|
| `value` | `""` | Reas olev tekst (`entry.value` alias). |
| `label_text` | `""` | Pealdis ühe `~A~`-lõiguga. |
| `label_width` | `12` | Veerud, mille pealdis võtab enne rea algust. |
| `history_id` | `""` | Ajalugu, kuhu rida jätab meelde; selle nimetamine näitab nuppu `▐↓▌`, mis võtab kolm veergu. |
| `choices` | `[]` | Fikseeritud loend, mille nupp avab ajaloo asemel. |
| `key` | `""` | Mida väli nime järgi muudab, lehe jaoks, mis annab oma väljadele algväärtused ja kogub need kokku. |

Selle osadel on id-d: `caption` (`Label`), `entry` (`InputLine`) ja `history` (nupp).

## Klahvid

| Klahv | Mida see teeb |
|---|---|
| Alt+täht | Viib klaviatuuri reale; täht on see, mille pealdis märgib |
| Down | Avab ajaloo või valikud |

Kõik muud klahvid kuuluvad vidinale [InputLine](input-line.md).

## Vaata ka

- [`Field` teegi teatmikus](../../../reference/navml/widgets/dialog/field/field.md#field)
- [InputLine](input-line.md), [Label](label.md), [HistoryList](history-list.md), [MaskedField](masked-field.md)
- [Dialoogiaknad ja juhtelemendid](../09-dialogs-and-controls.md)
