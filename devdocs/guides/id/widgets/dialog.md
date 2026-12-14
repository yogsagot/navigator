<!-- source: 1cf80c3f3072 -->
# Dialog

Kotak modal berbingkai di tengah layar dengan sebaris tombol dan sebuah jawaban: `TDialog` dari Turbo Vision. Setiap
kontrol lain di galeri widget ini biasanya berada di dalamnya. Kotak dialog adalah [Modal](modal.md) dengan tombol.

![Kotak dialog yang menanyakan apakah sebuah berkas akan dihapus, dengan Yes dan No](../../en/widgets/shots/dialog.svg)

## Dalam markup

```nml
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText

#: Ask before erasing a file.
EraseDialog(Dialog):
    modal_width: 44
    modal_height: 10
    title: "Erase"
    buttons: "yes-no"
    help_topic: "file-operations.md#erase"

    StaticText:
        x: 2
        y: 2
        anchors:
            right: 2
        text: "Erase readme.txt?"

    CheckBoxes:
        id: options
        x: 2
        y: 4
        height: 1
        anchors:
            right: 2
        items: ["~W~ipe the contents first"]
```

## Dalam Python

<!-- shot: 50x12 -->
```python
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText


def example() -> Dialog:
    dialog = Dialog(title="Erase", buttons="yes-no", modal_width=44, modal_height=10)
    StaticText(parent=dialog, x=2, y=2, width=40, text="Erase readme.txt?")
    CheckBoxes(parent=dialog, x=2, y=4, width=40, height=1, items=["~W~ipe the contents first"])
    return dialog
```

## Menjalankannya dan membaca jawabannya

`execute(app)` menampilkan kotak dialog dan menjawab ketika kotak itu ditutup. Handler tidak pernah menunggunya
(await): handler memulai task yang menunggunya, atau frame loop akan mengalami deadlock.

```python
from navkit.widget import Widget
from navml.widgets.dialog.dialog import Dialog


class Files(Widget):
    async def on_erase(self, event) -> bool:
        self.spawn(self._erase())            # start it; do not await it here
        return True

    async def _erase(self) -> None:
        dialog = Dialog(title="Erase", prompt="Erase readme.txt?", buttons="yes-no")
        if await dialog.execute(self.application):
            ...                              # Yes
```

Jawabannya bergantung pada baris tombol; OK menjawab apa pun yang dikembalikan oleh `accept()`:

```python
from typing import Any

from navml.widgets.dialog.dialog import Dialog


class RenameDialog(Dialog):
    def valid(self) -> bool:
        return bool(self.name.value.strip())    # False keeps the dialog open

    def accept(self) -> Any:
        return self.name.value.strip()          # what OK answers
```

## Properti

| Properti | Bawaan | Artinya |
|---|---|---|
| `title` | `""` | Keterangan di tepi atas. |
| `buttons` | `"ok-cancel"` | Barisnya: `ok`, `ok-cancel`, `ok-cancel-help`, `yes-no`, `yes-no-cancel` atau `none`. |
| `prompt` | `""` | Sebaris teks di atas tombol-tombol. |
| `modal_width`, `modal_height` | `50`, `10` | Ukuran yang dimintanya; kotak diletakkan di tengah. |
| `first_focus` | `None` | Kontrol yang pertama kali menerima papan ketik. |
| `help_topic` | `""` | Apa yang ditampilkan F1 selama papan ketik berada di sini. |
| `closable` | `True` | Apakah sudut `[■]` digambar dan menutupnya. |
| `close_on_outside_click` | `False` | Apakah klik di luar membatalkannya, seperti Esc. |
| `buttons_row` | miliknya sendiri | Tombol-tombol milik kotak dialog sendiri, terakhir dalam urutan tab; daftarkan tombol Anda sendiri dengan `buttons: "none"`. |

| Jawaban | Baris |
|---|---|
| `accept()` / `None` | OK / Batal atau Esc |
| `True` / `False` / `None` | Ya / Tidak / Batal atau Esc |

## Tombol

| Tombol | Fungsinya |
|---|---|
| Tab, Shift+Tab | Kontrol berikutnya atau sebelumnya; tombol-tombol kotak dialog datang terakhir |
| Alt+huruf | Kontrol yang keterangannya menandai huruf itu dengan `~` |
| Enter | Tombol bawaan (OK, Ya) |
| Esc | Batal: kotak dialog menjawab `None` |

## Lihat juga

- [`Dialog` di referensi pustaka](../../../reference/navml/widgets/dialog/dialog/dialog.md#dialog)
- [Modal](modal.md), [ButtonRow](button-row.md), [GroupBox](group-box.md)
- [Kotak dialog dan kontrol](../09-dialogs-and-controls.md)
