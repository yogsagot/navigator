<!-- source: c05477d6bb32 -->
# Button

Kotak yang dapat ditekan, dengan keterangan di tengah dan bayangan setengah blok: `TButton` milik Turbo Vision
sebagaimana DOS Navigator menggambarnya. `►` dan `◄` menandai tombol yang akan ditekan oleh Enter. Saat ditekan, ia
meminta `command`-nya, atau memancarkan klik.

![Kotak dialog dengan tombol Browse di samping sebuah bidang, di atas OK dan Cancel](../../en/widgets/shots/button.svg)

## Dalam markup

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field

#: Pick a directory to copy into.
TargetDialog(Dialog):
    modal_width: 50
    modal_height: 10
    title: "Copy"

    Field:
        id: target
        y: 2
        anchors:
            left: 2
            right: 2
        label_text: "~T~o"
        label_width: 4

    Button:
        id: browse
        x: 2
        y: 4
        width: 14
        height: 2
        text: "~B~rowse..."
        on_click: root.close("browse")
```

Sebuah tombol tingginya dua baris (mukanya dan bayangannya) dan satu kolom lebih lebar daripada mukanya. `on_click:`
adalah handler satu baris; tanpa baris itu, klik pada anak yang memiliki `id` sampai ke bagian Python sebagai
`on_<id>_click`:

```python
from navkit.events import Event
from navml.widgets.dialog.dialog import Dialog


class TargetDialog(Dialog):
    async def on_browse_click(self, event: Event) -> bool:
        self.target.value = "/srv/backup/"
        return True
```

## Dalam Python

<!-- shot: 56x12 -->
```python
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field


def example() -> Dialog:
    dialog = Dialog(title="Copy", modal_width=50, modal_height=10)
    target = Field(parent=dialog, x=2, y=2, width=46, label_text="~T~o", label_width=4)
    target.value = "/srv/backup/"
    Button("~B~rowse...", parent=dialog, x=2, y=4, width=14, height=2)
    return dialog
```

Tombol yang menjalankan perintah alih-alih memancarkan klik menerimanya sebagai `command=`: kelas atau instans
perintah, yang diminta sebagaimana sebuah tombol pintas atau butir menu memintanya.

## Properti

| Properti | Bawaan | Artinya |
|---|---|---|
| `text` | `""` | Keterangannya, dengan satu potongan `~A~` yang menandai huruf yang menekannya. |
| `default` | `False` | Apakah Enter menekan tombol ini dari mana saja di dalam kotak dialog. Satu per kotak dialog. |
| `command` | `None` | Kelas atau instans perintah yang diminta saat ditekan; `None` memancarkan klik sebagai gantinya. |
| `flat` | `False` | Digambar tanpa bayangan, mukanya mengisi persegi panjang: tombol kecil satu baris di samping sebuah baris. |
| `down` | `False` | Apakah ia digambar dalam keadaan tertekan: ditahan di bawah mouse atau di bawah Space. |

## Peristiwa dan tombol

| Peristiwa | Kapan |
|---|---|
| `ClickEvent` (`on_click`) | Ditekan oleh Enter, Space, Alt+huruf-nya atau klik, dan tidak memiliki `command` |

| Tombol | Fungsinya |
|---|---|
| Enter, Space | Menekannya; Space mengeklik saat dilepaskan |
| Alt+huruf | Mengambil papan ketik dan menekan, dari mana saja di dalam kotak dialog |
| Left, Up, Right, Down | Papan ketik pindah ke tombol tetangga dalam barisnya |

Klik terjadi saat tombol mouse dilepaskan di atasnya. Tooltip-nya menyebutkan tombol yang menekannya.

## Lihat juga

- [`Button` di referensi pustaka](../../../reference/navml/widgets/dialog/button/button.md#button)
- [ButtonRow](button-row.md), [Dialog](dialog.md)
- [Kotak dialog dan kontrol](../09-dialogs-and-controls.md), [Peristiwa, perintah dan tombol](../05-events-commands-keys.md)
