<!-- source: ea6e78e6edaf -->
# DropDown

Kotak yang diturunkan sebuah tombol di atas baris kotak dialog: berbingkai, berbayang, diletakkan di atas kotak
dialog sebagai modal, dan diturunkan kembali oleh Esc, oleh sebuah pilihan, atau oleh klik di luarnya. Ini bukan
widget yang Anda tempatkan, melainkan dasar bersama ketiga drop-down (daftar tarik-turun) pustaka --
[HistoryList](history-list.md) (sebuah daftar), `Calendar` milik [DateButton](date-button.md) (sebuah bulan) dan
`TimePicker` milik [TimeButton](time-button.md) (sebuah muka jam) -- serta dasar drop-down buatan Anda sendiri.

![Bidang pilihan dengan daftar penggunanya diturunkan di atas kotak dialog](../../en/widgets/shots/drop-down.svg)

## Dalam markup

Drop-down tidak pernah dideklarasikan: yang dideklarasikan adalah tombol yang menurunkannya. Di sini `▐↓▌` milik
sebuah [ChoiceField](choice-field.md) menurunkan `HistoryList` berisi `choices`-nya:

```nml
from navml.widgets.dialog.choice_field import ChoiceField
from navml.widgets.dialog.dialog import Dialog

#: Give a file to another user.
OwnerDialog(Dialog):
    modal_width: 40
    modal_height: 11
    title: "Owner"

    ChoiceField:
        id: owner
        y: 2
        anchors:
            left: 2
            right: 2
        label_text: "~O~wner"
        label_width: 8
        choices: ["root", "daemon", "www-data", "nobody", "backup"]
```

## Dalam Python

<!-- shot: 46x13 -->
```python
from navml.widgets.dialog.choice_field import ChoiceField
from navml.widgets.dialog.dialog import Dialog


def example() -> Dialog:
    dialog = Dialog(title="Owner", modal_width=40, modal_height=11)
    owner = ChoiceField(parent=dialog, x=2, y=2, width=36, label_text="~O~wner", label_width=8)
    owner.choices = ["root", "daemon", "www-data", "nobody", "backup"]
    owner.value = "www-data"
    dialog.owner = owner
    return dialog
```

`dialog.owner.entry.drop()` menurunkannya dari kode, seperti yang dilakukan sebuah tombol atau klik pada baris itu.

## Drop-down buatan sendiri

Campurkan `DropDown` sesudah view yang menjadi wujudnya, tempatkan dengan `pin_rect` dalam koordinat layar dan
serahkan ke `overlay` milik aplikasi. `close()` menurunkannya kembali:

```python
from navkit.widget import Widget
from navml.widgets.dialog.drop_down import DropDown
from navml.widgets.dialog.list_viewer import ListViewer


class ColourList(ListViewer, DropDown):
    """The sixteen colour names, dropped under a line; Enter puts one in it."""

    def __init__(self, line: Widget, **kwargs) -> None:
        super().__init__(**kwargs)
        self.line = line

    async def choose(self) -> bool:
        if self.selected is not None:
            self.line.value = self.selected
        self.close()
        return True


def drop_colours(line: Widget) -> None:
    box = ColourList(line, items=["black", "blue", "green", "cyan"])
    x, y = line.offset()
    box.pin_rect(x + line.x - 1, y + line.y + 1, line.width + 2, 6)
    line.application.overlay(box)
```

## Properti

| Properti | Bawaan | Artinya |
|---|---|---|
| `close_on_outside_click` | `True` | Apakah klik di luarnya menutupnya, seperti Esc. |
| `shadow` | `True` | Memberi bayangan seperti jendela (atribut kelas). |

Ia modal sejak awal: keyboard tetap di dalamnya sampai ia ditutup.

## Tombol

| Tombol | Fungsinya |
|---|---|
| Esc | Menutupnya tanpa memilih apa pun |
| Enter, klik ganda | Memilih (`choose()` milik view itu sendiri) |

Tombol-tombol milik view itu sendiri didahulukan: `HistoryList` bergerak dengan tombol panah dan mencari saat Anda
mengetik.

## Lihat juga

- [`DropDown` di referensi pustaka](../../../reference/navml/widgets/dialog/drop_down/drop_down.md#dropdown)
- [HistoryList](history-list.md), [ChoiceField](choice-field.md), [DateButton](date-button.md),
  [TimeButton](time-button.md)
- [Kotak dialog dan kontrol](../09-dialogs-and-controls.md)
