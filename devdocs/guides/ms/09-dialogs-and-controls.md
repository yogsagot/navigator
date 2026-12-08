<!-- source: 6b5688c2e2ed -->
# Kotak dialog dan kawalan

Kotak dialog ialah sebuah [`Dialog`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialog): kotak modal berbingkai di tengah skrin, dengan sebaris butang dan satu jawapan. Halaman ini membina sebuah kotak dialog, menjalankannya dan membaca jawapannya.

## Kotak dialog dalam penanda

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

- `modal_width`/`modal_height` menentukan saiz kotak; kelas asas meletakkannya di tengah.
- Tanpa baris `buttons:`, kotak dialog menunjukkan OK dan Batal di bahagian bawah.
- Tab bergerak melalui kawalan mengikut susunan pepohon, dengan butang kotak dialog itu sendiri paling akhir. Alt+huruf mencapai kawalan yang kapsyennya menandakan huruf itu dengan `~`.

## Kawalan

| Kawalan | Apa yang dipegangnya |
|---|---|
| [`StaticText`](../../reference/navml/widgets/dialog/static_text/static_text.md#statictext) | `text`, dibalut dengan `wrap: True`; tidak pernah menerima fokus |
| [`Label`](../../reference/navml/widgets/dialog/label/label.md#label) | kapsyen yang huruf `~X~`nya memberi fokus kepada `link`nya |
| [`InputLine`](../../reference/navml/widgets/dialog/input_line/input_line.md#inputline) | satu baris teks, `value`; `password: True` menunjukkan `*` |
| [`Field`](../../reference/navml/widgets/dialog/field/field.md#field) | sebuah `Label`, sebuah `InputLine` dan butang sejarah pilihan dalam satu baris; `value`, `label_text`, `label_width`, `history_id` |
| [`CheckBoxes`](../../reference/navml/widgets/dialog/check_boxes/check_boxes.md#checkboxes) | `items`; `value` ialah set bit, bit *i* untuk item *i* |
| [`RadioButtons`](../../reference/navml/widgets/dialog/radio_buttons/radio_buttons.md#radiobuttons) | `items`; `value` ialah indeks yang dipilih |
| [`Button`](../../reference/navml/widgets/dialog/button/button.md#button) | `text`, `default`, `command`; memancarkan `ClickEvent` |
| [`ListViewer`](../../reference/navml/widgets/dialog/list_viewer/list_viewer.md#listviewer) | `items` dan `cursor` |

Kawalan satu baris (`Label`, `InputLine`, `Field`, `StaticText`) secara lalai setinggi satu baris; jangan tulis `height: 1` di bawahnya.

### Sejarah

`history_id` pada sebuah `Field` menambah butang `▐↓▌` yang menurunkan senarai baris yang pernah ditaip ke dalam medan dengan id itu. OK merekodkan baris itu; Batal tidak. Id ialah rentetan biasa yang dikongsi antara kotak dialog:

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

Senarai tetap sebagai ganti sejarah: tetapkan `choices` medan itu dari Python (`self.target.choices = ["/", "/tmp"]`).

## Butang

`buttons:` memilih baris butang yang ditunjukkan oleh kotak dialog:

| `buttons` | Baris | Jawapan |
|---|---|---|
| `"ok"` | OK | `accept()` |
| `"ok-cancel"` (lalai) | OK, Batal | `accept()`, `None` |
| `"ok-cancel-help"` | OK, Batal, Bantuan | seperti di atas |
| `"yes-no"` | Ya, Tidak | `True`, `False`; Esc `None` |
| `"yes-no-cancel"` | Ya, Tidak, Batal | `True`, `False`, `None` |
| `"none"` | tiada | apa sahaja yang dikatakan oleh butang kotak dialog itu sendiri |

Butang lain: tulis `buttons: "none"`, letakkan butang anda sendiri dalam sebuah [`ButtonRow`](../../reference/navml/widgets/dialog/button_row/button_row.md#buttonrow) dan senaraikannya dalam `buttons_row`, supaya butang itu datang paling akhir dalam susunan tab.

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

- `default: True` ialah butang yang ditekan oleh Enter di mana-mana sahaja fokus berada.
- `command:` membuat butang meminta arahan, seperti yang dilakukan oleh kekuncinya, dan bukannya memancarkan klik.
- `prompt` ialah mesej di atas butang; ia ditunjukkan hanya selagi tidak kosong.

## Menjalankan kotak dialog

[`Dialog.execute()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogexecute) menunjukkan kotak dialog dan mengembalikan jawapannya apabila kotak itu ditutup. **Pengendali memulakannya lalu kembali; ia tidak pernah menunggunya (await)**, kerana pengendali itu memegang gelung yang sepatutnya melukis kotak dialog. `execute()` menimbulkan ralat jika anda mencubanya.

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

Kotak mesej tidak memerlukan dokumen tersendiri:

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

## Kotak dialog yang dibina dalam Python, dijalankan tanpa skrin

Perkara yang sama berfungsi tanpa penanda langsung. Anak sebuah kotak dialog mengekalkan geometri yang diberikan kepadanya:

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

## Pengesahan

[`valid()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogvalid) ditanya sebelum OK menutup kotak dialog. Kembalikan False untuk mengekalkannya di skrin bersama apa yang telah ditaip oleh pengguna; nyatakan sendiri sebabnya.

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

Bertanya sebelum kotak dialog ditolak (Esc, ikon tutup, klik di luarnya) dilakukan oleh [`must_ask()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogmust_ask) dan [`ask_to_close()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogask_to_close), pasangan yang sama seperti pada tetingkap (lihat [Tetingkap dan menu](10-windows-and-menus.md#bertanya-sebelum-menutup)).

Dari Python, [`close(result)`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogclose) menutup kotak dialog dengan jawapan itu.

## Empat peraturan

- **Pengendali memulakan kotak dialog; ia tidak menunggunya.** `self.spawn(self.work())`, kemudian `await dialog.execute()` di dalam `work`.
- **Geometri kotak dialog diikat.** Tetapkan `modal_width`/`modal_height`, jangan sekali-kali `width`/`height`: saiz literal ditimpa menjadi skrin penuh apabila kotak dialog ditunjukkan, dan memberikan nilai di atas ikatan kelas asas menimbulkan ralat.
- **Kawalan kotak dialog terbitan datang selepas butang kelas asasnya dalam pepohon.** `Dialog` memindahkan butangnya sendiri ke hujung susunan tab; kotak dialog yang mempunyai butang sendiri menyenaraikannya dalam `buttons_row`.
- **Kesan (effect) diletakkan dalam `mounted()`, bukan `__init__`**, kerana kotak dialog dialih keluar apabila ditutup dan itu melupuskan kesannya.

## Susun atur

Susun atur meletakkan anak-anaknya; anak itu tidak mengambil `x`/`y`/`anchors`. Setiap anak meminta ruang dengan petunjuk gaya: `basis` (sel), `grow` (bahagian daripada baki ruang, 1 secara lalai).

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

`HorizontalLayout`, `VerticalLayout`, `GridLayout`, `DockLayout` dan `StackLayout` terletak dalam `navml/widgets/layout/`.
