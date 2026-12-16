<!-- source: 42c4982f6bf9 -->
# Field

Paraksts i rinda, kuru jis nūsauc, vīns blokus ūtram, ar naoblygatu pogu `▐↓▌`, kas izmat agruok īroksteitys rindys:
[Label](label.md), [InputLine](input-line.md) i [History](history-list.md) poga vīnā rindā. Taids ir parostais veids,
kai dialogi prosa vīnu teksta rindu.

![Divi lauki dialogā, pyrmajam ir vāsturis poga](../../en/widgets/shots/field.svg)

## Īzeimēšonā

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

Lauks ir vīnu rindu augsts; naraksteit `height: 1`. Rindys, īroksteitys laukūs ar vīnu `history_id`, pīduovoj vysi
jī; OK rindu īraksta, Atceļt na.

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

`value` sasnīdz īkšejū rindu (`field.entry.value`) obejuos virzīnuos; nūlaseit jū nu `accept()`.

## Eipašeibys

| Eipašeiba | Nūklusiejums | Kas tys ir |
|---|---|---|
| `value` | `""` | Teksts rindā (`entry.value` aliass). |
| `label_text` | `""` | Paraksts ar vīnu `~A~` atzeimi. |
| `label_width` | `12` | Kolonys, kurys aizjam paraksts, pyrma suocās rinda. |
| `history_id` | `""` | Vāsture, kurā rinda atguodoj; jū nūsaucūt, paruodās poga `▐↓▌`, kura aizjam treis kolonys. |
| `choices` | `[]` | Nūteikts saroksts, kū poga izmat vāsturis vītā. |
| `key` | `""` | Kū lauks redigej, piec vuorda, lopai, kura sovim laukim dūd vierteibys i jūs savuoc. |

Juo daļom ir id: `caption` (`Label`), `entry` (`InputLine`) i `history` (poga).

## Tausteni

| Tausteņs | Kū dora |
|---|---|
| Alt+burts | Īlik tastaturu rindā; burts ir tys, kū atzeimej paraksts |
| Down | Izmat vāsturi voi izvielis |

Vysi cyti tausteni ir [InputLine](input-line.md) tausteni.

## Verīs ari

- [`Field` bibliotekys rūkysgruomotā](../../../reference/navml/widgets/dialog/field/field.md#field)
- [InputLine](input-line.md), [Label](label.md), [HistoryList](history-list.md), [MaskedField](masked-field.md)
- [Dialogi i vadeiklys](../09-dialogs-and-controls.md)
