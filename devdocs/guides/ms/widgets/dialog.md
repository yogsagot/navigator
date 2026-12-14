<!-- source: 1cf80c3f3072 -->
# Dialog

Kotak modal yang berbingkai dan di tengah, dengan sebaris butang dan satu jawapan: `TDialog` Turbo Vision. Setiap
kawalan lain dalam galeri widget ini biasanya tinggal di dalam satu kotak dialog. Kotak dialog ialah
[Modal](modal.md) dengan butang.

![Kotak dialog yang bertanya sama ada hendak memadam fail, dengan Yes dan No](../../en/widgets/shots/dialog.svg)

## Dalam penanda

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

## Menjalankannya dan membaca jawapannya

`execute(app)` memaparkan kotak dialog dan menjawab apabila ia ditutup. Pengendali tidak pernah menunggunya (await):
ia memulakan tugasan yang menunggunya, jika tidak gelung bingkai akan terkunci mati (deadlock).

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

Apa yang dijawabnya bergantung pada baris butang; OK menjawab apa sahaja yang dipulangkan oleh `accept()`:

```python
from typing import Any

from navml.widgets.dialog.dialog import Dialog


class RenameDialog(Dialog):
    def valid(self) -> bool:
        return bool(self.name.value.strip())    # False keeps the dialog open

    def accept(self) -> Any:
        return self.name.value.strip()          # what OK answers
```

## Sifat

| Sifat | Lalai | Maksudnya |
|---|---|---|
| `title` | `""` | Kapsyen pada tepi atas. |
| `buttons` | `"ok-cancel"` | Baris butang: `ok`, `ok-cancel`, `ok-cancel-help`, `yes-no`, `yes-no-cancel` atau `none`. |
| `prompt` | `""` | Sebaris teks di atas butang. |
| `modal_width`, `modal_height` | `50`, `10` | Saiz yang dimintanya; ia diletakkan di tengah. |
| `first_focus` | `None` | Kawalan yang pertama menerima papan kekunci. |
| `help_topic` | `""` | Apa yang dipaparkan oleh F1 selagi papan kekunci berada di sini. |
| `closable` | `True` | Sama ada penjuru `[■]` dilukis dan menutupnya. |
| `close_on_outside_click` | `False` | Sama ada klik di luarnya membatalkannya, seperti Esc. |
| `buttons_row` | miliknya sendiri | Butang-butang kotak dialog itu sendiri, terakhir dalam susunan tab; senaraikan butang anda sendiri dengan `buttons: "none"`. |

| Jawapan | Baris |
|---|---|
| `accept()` / `None` | OK / Cancel atau Esc |
| `True` / `False` / `None` | Yes / No / Cancel atau Esc |

## Kekunci

| Kekunci | Fungsinya |
|---|---|
| Tab, Shift+Tab | Kawalan seterusnya atau sebelumnya; butang-butang kotak dialog datang terakhir |
| Alt+huruf | Kawalan yang kapsyennya menandakan huruf itu dengan `~` |
| Enter | Butang lalai (OK, Yes) |
| Esc | Batal: kotak dialog menjawab `None` |

## Lihat juga

- [`Dialog` dalam rujukan pustaka](../../../reference/navml/widgets/dialog/dialog/dialog.md#dialog)
- [Modal](modal.md), [ButtonRow](button-row.md), [GroupBox](group-box.md)
- [Kotak dialog dan kawalan](../09-dialogs-and-controls.md)
