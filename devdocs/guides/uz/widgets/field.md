<!-- source: 42c4982f6bf9 -->
# Field

Yonma-yon turgan sarlavha va u nomlaydigan satr, avval terilgan qatorlarni ochadigan ixtiyoriy `▐↓▌` tugmasi bilan:
bir qatorda [Label](label.md), [InputLine](input-line.md) va [History](history-list.md) tugmasi. Aksariyat muloqot
oynalari bir qator matnni shu yoʻl bilan soʻraydi.

![Muloqot oynasidagi ikkita maydon, birinchisida tarix tugmasi bor](../../en/widgets/shots/field.svg)

## Belgilashda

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

Maydon bir qator balandlikda; `height: 1` deb yozmang. Bir xil `history_id` li maydonlarga terilgan qatorlarni ularning
hammasi taklif qiladi; OK qatorni yozib qoʻyadi, Cancel yozmaydi.

## Python da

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

`value` ichkaridagi satrga (`field.entry.value`) ikki yoʻnalishda ham yetib boradi; uni `accept()` dan oʻqing.

## Xususiyatlar

| Xususiyat | Standart | Nima u |
|---|---|---|
| `value` | `""` | Satrdagi matn (`entry.value` ning taxallusi). |
| `label_text` | `""` | Bitta `~A~` boʻlagi bor sarlavha. |
| `label_width` | `12` | Satr boshlanishidan oldin sarlavha egallaydigan ustunlar. |
| `history_id` | `""` | Satr eslab qoladigan tarix; uni nomlash uch ustun egallaydigan `▐↓▌` tugmasini koʻrsatadi. |
| `choices` | `[]` | Tugma tarix oʻrniga ochadigan qatʼiy roʻyxat. |
| `key` | `""` | Maydonlarini toʻldirib, keyin yigʻib oladigan sahifa uchun maydon nomi boʻyicha nimani tahrirlashi. |

Uning qismlarida id lar bor: `caption` (`Label`), `entry` (`InputLine`) va `history` (tugma).

## Tugmalar

| Tugma | Nima qiladi |
|---|---|
| Alt+harf | Klaviaturani satrga qoʻyadi; harf -- sarlavha belgilagan harf |
| Down | Tarixni yoki tanlovlarni ochadi |

Qolgan har bir tugma [InputLine](input-line.md) niki.

## Shuningdek qarang

- [`Field` kutubxona maʼlumotnomasida](../../../reference/navml/widgets/dialog/field/field.md#field)
- [InputLine](input-line.md), [Label](label.md), [HistoryList](history-list.md), [MaskedField](masked-field.md)
- [Muloqot oynalari va boshqaruv elementlari](../09-dialogs-and-controls.md)
