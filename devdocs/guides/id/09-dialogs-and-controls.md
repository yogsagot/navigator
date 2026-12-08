<!-- source: 6b5688c2e2ed -->
# Kotak dialog dan kontrol

Kotak dialog adalah sebuah [`Dialog`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialog): kotak modal
berbingkai di tengah layar, dengan sebaris tombol dan sebuah jawaban. Halaman ini membangun satu kotak dialog,
menjalankannya, dan membaca jawabannya.

## Kotak dialog dalam markup

```nml
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.radio_buttons import RadioButtons

#: Find files by name.
FindDialog(Dialog):
    modal_width: 50
    modal_height: 13
    title: "Find files"
    help_topic: "find.md"

    Field:
        id: mask
        y: 2
        anchors:
            left: 2
            right: 2
        label_text: "~M~ask"
        label_width: 8
        history_id: "find_mask"

    CheckBoxes:
        id: options
        y: 4
        height: 2
        anchors:
            left: 2
            right: 2
        items: ["~C~ase sensitive", "~H~idden files"]

    Label:
        x: 2
        y: 7
        width: 12
        text: "~W~here"
        link: where

    RadioButtons:
        id: where
        x: 14
        y: 7
        height: 1
        anchors:
            right: 2
        items: ["~H~ere", "~E~verywhere"]
```

```python
# find_dialog.py
from typing import Any

from navml.widgets.dialog.dialog import Dialog


class FindDialog(Dialog):
    def accept(self) -> Any:
        """What OK answers: the mask, the two options and where to look."""
        return (
            self.mask.value,
            bool(self.options.value & 1),
            bool(self.options.value & 2),
            ("here", "everywhere")[self.where.value],
        )
```

- `modal_width`/`modal_height` menentukan ukuran kotak; kelas dasar menempatkannya di tengah.
- Tanpa baris `buttons:`, kotak dialog menampilkan OK dan Batal di bagian bawah.
- Tab berpindah melalui kontrol menurut urutan pohon, dengan tombol milik kotak dialog itu sendiri paling akhir.
  Alt+huruf menuju kontrol yang keterangannya menandai huruf itu dengan `~`.

## Kontrol

| Kontrol | Isinya |
|---|---|
| [`StaticText`](../../reference/navml/widgets/dialog/static_text/static_text.md#statictext) | `text`, dibungkus per baris dengan `wrap: True`; tidak pernah mendapat fokus |
| [`Label`](../../reference/navml/widgets/dialog/label/label.md#label) | keterangan yang huruf `~X~`-nya memberi fokus ke `link`-nya |
| [`InputLine`](../../reference/navml/widgets/dialog/input_line/input_line.md#inputline) | satu baris teks, `value`; `password: True` menampilkan `*` |
| [`Field`](../../reference/navml/widgets/dialog/field/field.md#field) | sebuah `Label`, sebuah `InputLine`, dan tombol riwayat opsional dalam satu baris; `value`, `label_text`, `label_width`, `history_id` |
| [`CheckBoxes`](../../reference/navml/widgets/dialog/check_boxes/check_boxes.md#checkboxes) | `items`; `value` adalah himpunan bit, bit *i* untuk butir *i* |
| [`RadioButtons`](../../reference/navml/widgets/dialog/radio_buttons/radio_buttons.md#radiobuttons) | `items`; `value` adalah indeks yang dipilih |
| [`Button`](../../reference/navml/widgets/dialog/button/button.md#button) | `text`, `default`, `command`; memancarkan `ClickEvent` |
| [`ListViewer`](../../reference/navml/widgets/dialog/list_viewer/list_viewer.md#listviewer) | `items` dan sebuah `cursor` |

Kontrol satu baris (`Label`, `InputLine`, `Field`, `StaticText`) secara bawaan tingginya satu baris; jangan menulis
`height: 1` di bawahnya.

### Riwayat

`history_id` pada sebuah `Field` menambahkan tombol `▐↓▌` yang membuka daftar baris yang sebelumnya diketik ke dalam
field dengan id tersebut. OK mencatat baris itu; Batal tidak. Id adalah string biasa yang dipakai bersama oleh
berbagai kotak dialog:

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field

GotoDialog(Dialog):
    modal_width: 40
    modal_height: 8
    title: "Go to"

    Field:
        id: target
        y: 2
        anchors:
            left: 2
            right: 2
        label_text: "~D~irectory"
        label_width: 11
        history_id: "goto"
```

Daftar tetap sebagai ganti riwayat: tetapkan `choices` field itu dari Python (`self.target.choices = ["/", "/tmp"]`).

## Tombol

`buttons:` memilih baris tombol yang ditampilkan kotak dialog:

| `buttons` | Baris | Jawaban |
|---|---|---|
| `"ok"` | OK | `accept()` |
| `"ok-cancel"` (bawaan) | OK, Batal | `accept()`, `None` |
| `"ok-cancel-help"` | OK, Batal, Bantuan | seperti di atas |
| `"yes-no"` | Ya, Tidak | `True`, `False`; Esc `None` |
| `"yes-no-cancel"` | Ya, Tidak, Batal | `True`, `False`, `None` |
| `"none"` | tidak ada | apa pun yang dijawab tombol milik kotak dialog itu sendiri |

Tombol lain: tulis `buttons: "none"`, letakkan tombol Anda sendiri dalam sebuah
[`ButtonRow`](../../reference/navml/widgets/dialog/button_row/button_row.md#buttonrow) dan cantumkan di `buttons_row`,
agar tombol-tombol itu berada paling akhir dalam urutan Tab.

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.button_row import ButtonRow
from navml.widgets.dialog.commands import Help
from navml.widgets.dialog.dialog import Dialog

OverwriteQuery(Dialog):
    modal_width: 46
    modal_height: 8
    title: "File exists"
    prompt: "Overwrite the file?"
    buttons: "none"
    buttons_row: (overwrite, skip, cancel_all, helper)

    ButtonRow:
        anchors:
            left: 0
            right: 0
            bottom: 2

        Button:
            id: overwrite
            text: "~O~verwrite"
            default: True
            on_click: root.close("overwrite")

        Button:
            id: skip
            text: "~S~kip"
            on_click: root.close("skip")

        Button:
            id: cancel_all
            text: "Cancel"
            on_click: root.close(None)

        Button:
            id: helper
            text: "Help"
            command: Help
```

- `default: True` adalah tombol yang ditekan oleh Enter di mana pun fokus berada.
- `command:` membuat tombol meminta sebuah perintah, seperti yang dilakukan tombol pintasnya, alih-alih memancarkan
  klik.
- `prompt` adalah pesan di atas tombol-tombol; pesan itu hanya tampil selama tidak kosong.

## Menjalankan kotak dialog

[`Dialog.execute()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogexecute) menampilkan kotak dialog dan
mengembalikan jawabannya saat kotak itu ditutup. **Sebuah handler memulainya lalu kembali; handler tidak pernah
meng-await-nya**, karena handler itu memegang event loop yang seharusnya menggambar kotak dialog. `execute()`
memunculkan eksepsi jika Anda mencobanya.

```python
from navkit.commands import Command
from navkit.widget import Widget


class FindFiles(Command):
    title = "Find"


class Browser(Widget):
    async def on_find_files(self, event: FindFiles) -> bool:
        self.spawn(self.find())          # start it; do not await it here
        return True

    async def find(self) -> None:
        from mypackage.find_dialog import FindDialog

        answer = await FindDialog().execute(self.application)
        if answer is None:               # Cancel, Esc or the close icon
            return
        mask, case, hidden, where = answer
        ...
```

Kotak pesan tidak memerlukan dokumen tersendiri:

```python
from navkit.i18n import tr
from navml.widgets import Dialog


async def confirm_delete(app, name: str) -> bool:
    answer = await Dialog(
        title=tr("Delete"),
        prompt=tr("Delete {name}?").format(name=name),
        buttons="yes-no",
    ).execute(app)
    return answer is True
```

## Kotak dialog yang dibangun dengan Python, dijalankan headless

Hal yang sama dapat dilakukan tanpa markup sama sekali. Anak-anak sebuah kotak dialog mempertahankan geometri yang
diberikan kepadanya:

<!-- test -->
```python
from navkit.application import Application
from navkit.events import KeyEvent
from navkit.widget import Widget
from navml.widgets import CheckBoxes, Dialog, Field
from navigator.testing import FakeTerminal, Until, run_app


class AskName(Dialog):
    def __init__(self, **kwargs) -> None:
        super().__init__(title="Name", modal_width=40, modal_height=9, **kwargs)
        self.name_field = Field(parent=self, x=2, y=2, width=36, label_text="~N~ame", label_width=6)
        self.upper = CheckBoxes(parent=self, x=2, y=4, width=36, height=1, items=["~U~pper case"])

    def accept(self):
        text = self.name_field.value
        return text.upper() if self.upper.value & 1 else text


answers = []


async def ask(app: Application) -> None:
    answers.append(await AskName().execute(app))


app = Application(Widget(), terminal=FakeTerminal(60, 16))
run_app(app, [
    lambda app: app.spawn(ask(app)),
    *[KeyEvent(key=c, char=c) for c in "ada"],
    KeyEvent(key="u", alt=True),        # Alt+U ticks "Upper case"
    KeyEvent(key="enter"),              # the default button: OK
    Until(lambda app: answers),
])
assert answers == ["ADA"]
```

## Validasi

[`valid()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogvalid) ditanyakan sebelum OK menutup kotak
dialog. Kembalikan False untuk tetap menampilkannya beserta apa yang telah diketik pengguna; jelaskan sendiri
alasannya.

```python
from typing import Any

from navml.widgets.dialog.dialog import Dialog


class PortDialog(Dialog):
    def valid(self) -> bool:
        text = self.port.value.strip()
        if text.isdigit() and 0 < int(text) < 65536:
            return True
        self.prompt = "A port is a number from 1 to 65535."
        self.port.entry.focus()
        return False

    def accept(self) -> Any:
        return int(self.port.value)
```

Bertanya sebelum kotak ditutup tanpa jawaban (Esc, ikon tutup, klik di luar kotak) adalah tugas
[`must_ask()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogmust_ask) dan
[`ask_to_close()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogask_to_close), pasangan yang sama dengan
yang dimiliki jendela (lihat [Jendela dan menu](10-windows-and-menus.md#bertanya-sebelum-menutup)).

Dari Python, [`close(result)`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogclose) menutup kotak dialog
dengan jawaban tersebut.

## Empat aturan

- **Sebuah handler memulai kotak dialog; handler tidak menunggunya.** `self.spawn(self.work())`, lalu
  `await dialog.execute()` di dalam `work`.
- **Geometri kotak dialog diikat (bound).** Tetapkan `modal_width`/`modal_height`, jangan pernah `width`/`height`:
  ukuran literal ditimpa menjadi layar penuh saat kotak dialog ditampilkan, dan menetapkan nilai di atas binding
  kelas dasar memunculkan eksepsi.
- **Kontrol kotak dialog turunan berada setelah tombol-tombol kelas dasarnya di dalam pohon.** `Dialog` memindahkan
  tombolnya sendiri ke akhir urutan Tab; kotak dialog dengan tombolnya sendiri mencantumkannya di `buttons_row`.
- **Efek ditempatkan di `mounted()`, bukan di `__init__`**, karena kotak dialog dilepas saat ditutup dan hal itu
  membuang efek-efeknya.

## Tata letak

Sebuah tata letak (layout) menempatkan anak-anaknya; anak-anak itu tidak memakai `x`/`y`/`anchors`. Setiap anak
meminta ruang dengan petunjuk gaya: `basis` (sel), `grow` (bagian dari sisa ruang, secara bawaan 1).

```nml
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.layout.horizontal_layout import HorizontalLayout

TwoLists(HorizontalLayout):
    spacing: 1

    ListViewer:
        id: left
        style:
            basis: 20
            grow: 0

    ListViewer:
        id: right
```

`HorizontalLayout`, `VerticalLayout`, `GridLayout`, `DockLayout`, dan `StackLayout` berada di `navml/widgets/layout/`.
