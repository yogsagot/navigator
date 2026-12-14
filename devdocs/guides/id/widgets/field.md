<!-- source: 42c4982f6bf9 -->
# Field

Keterangan dan baris yang dinamainya, berdampingan, dengan tombol `▐↓▌` opsional yang menurunkan baris-baris yang
diketik sebelumnya: sebuah [Label](label.md), sebuah [InputLine](input-line.md) dan tombol [History](history-list.md)
dalam satu baris. Cara kebanyakan kotak dialog meminta satu baris teks.

![Dua bidang dalam sebuah kotak dialog, yang pertama dengan tombol riwayat](../../en/widgets/shots/field.svg)

## Dalam markup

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

Sebuah field setinggi satu baris; jangan menulis `height: 1`. Baris yang diketik ke dalam field dengan `history_id`
yang sama ditawarkan oleh semuanya; OK mencatat baris itu, Batal tidak.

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

`value` menjangkau baris di dalamnya (`field.entry.value`) ke dua arah; bacalah dari `accept()`.

## Properti

| Properti | Bawaan | Artinya |
|---|---|---|
| `value` | `""` | Teks di dalam baris (alias dari `entry.value`). |
| `label_text` | `""` | Keterangannya, dengan satu penanda `~A~`. |
| `label_width` | `12` | Jumlah kolom yang diambil keterangan sebelum baris dimulai. |
| `history_id` | `""` | Riwayat tempat baris itu disimpan; menamai satu riwayat menampilkan tombol `▐↓▌`, yang mengambil tiga kolom. |
| `choices` | `[]` | Daftar tetap yang diturunkan tombol sebagai ganti riwayat. |
| `key` | `""` | Apa yang disunting field ini, menurut nama, untuk halaman yang mengisi dan mengumpulkan field-fieldnya. |

Bagian-bagiannya memiliki id: `caption` (`Label`), `entry` (`InputLine`) dan `history` (tombolnya).

## Tombol

| Tombol | Fungsinya |
|---|---|
| Alt+huruf | Memindahkan papan ketik ke baris itu, dengan huruf yang ditandai keterangannya |
| Down | Menurunkan riwayat atau pilihan |

Setiap tombol lain adalah milik [InputLine](input-line.md).

## Lihat juga

- [`Field` di referensi pustaka](../../../reference/navml/widgets/dialog/field/field.md#field)
- [InputLine](input-line.md), [Label](label.md), [HistoryList](history-list.md), [MaskedField](masked-field.md)
- [Kotak dialog dan kontrol](../09-dialogs-and-controls.md)
