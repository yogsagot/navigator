<!-- source: 42c4982f6bf9 -->
# Field

Kapsyen dan baris yang dinamakannya, bersebelahan, dengan butang `▐↓▌` pilihan yang melungsurkan baris-baris yang
ditaip sebelum ini: [Label](label.md), [InputLine](input-line.md) dan butang [History](history-list.md) dalam satu
baris. Cara kebanyakan kotak dialog meminta sebaris teks.

![Dua medan dalam kotak dialog, yang pertama dengan butang sejarah](../../en/widgets/shots/field.svg)

## Dalam penanda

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

Medan setinggi satu baris; jangan tulis `height: 1`. Baris yang ditaip ke dalam medan-medan dengan `history_id` yang
sama ditawarkan oleh kesemuanya; OK merekodkan baris itu, Cancel tidak.

## Dalam Python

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

`value` mencapai baris di dalamnya (`field.entry.value`) dalam kedua-dua arah; bacanya dari `accept()`.

## Sifat

| Sifat | Lalai | Maksudnya |
|---|---|---|
| `value` | `""` | Teks dalam baris itu (alias bagi `entry.value`). |
| `label_text` | `""` | Kapsyen, dengan satu jujukan `~A~`. |
| `label_width` | `12` | Lajur yang diambil oleh kapsyen sebelum baris bermula. |
| `history_id` | `""` | Sejarah tempat baris itu mengingat; menamakannya memaparkan butang `▐↓▌`, yang mengambil tiga lajur. |
| `choices` | `[]` | Senarai tetap yang dilungsurkan oleh butang itu sebagai ganti sejarah. |
| `key` | `""` | Apa yang disunting oleh medan itu, mengikut nama, untuk halaman yang mengisi dan mengumpul medan-medannya. |

Bahagian-bahagiannya mempunyai id: `caption` (`Label`), `entry` (`InputLine`) dan `history` (butang itu).

## Kekunci

| Kekunci | Fungsinya |
|---|---|
| Alt+huruf | Meletakkan papan kekunci dalam baris itu, hurufnya ialah huruf yang ditandakan oleh kapsyen |
| Down | Melungsurkan sejarah atau pilihan-pilihannya |

Setiap kekunci lain ialah milik [InputLine](input-line.md).

## Lihat juga

- [`Field` dalam rujukan pustaka](../../../reference/navml/widgets/dialog/field/field.md#field)
- [InputLine](input-line.md), [Label](label.md), [HistoryList](history-list.md), [MaskedField](masked-field.md)
- [Kotak dialog dan kawalan](../09-dialogs-and-controls.md)
