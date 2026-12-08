<!-- source: a4f4642c6a46 -->
# Bahasa `.nml`

Sebuah dokumen `.nml` mendeklarasikan satu kelas widget: properti-propertinya, anak-anaknya dan cara penempatannya, serta reaksi satu baris terhadap peristiwa. Proses build mengubahnya menjadi Python (lihat [Komponen](08-components.md)). Sintaksnya berbasis indentasi, seperti Kivy; modelnya mengikuti QML: sebuah pohon widget yang nilai propertinya berupa ekspresi yang selalu mutakhir.

## Sebuah dokumen utuh

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field

#: Ask for a file's new name.
RenameDialog(Dialog):
    #: The name before the rename.
    property old_name: ""

    modal_width: 52
    modal_height: 10
    title: "Rename"

    Field:
        id: entry
        y: 2
        anchors:
            left: 2
            right: 14
        label_text: "~N~ew name"
        label_width: 10

    Button:
        id: browse
        y: 2
        width: 11
        height: 2
        anchors:
            right: 2
        text: "~B~rowse"

    CheckBoxes:
        id: options
        y: 4
        height: 1
        anchors:
            left: 2
            right: 2
        items: ["~K~eep the extension"]
        visible: "." in root.old_name
```

Dari atas ke bawah: impor Python, komentar dokumentasi `#:`, blok akar yang menyebutkan kelas beserta kelas dasarnya, sebuah properti yang dideklarasikan, tiga baris yang mengisi properti yang dideklarasikan kelas dasar, lalu tiga anak, masing-masing berupa blok tersendiri.

## Aturan leksikal

- Blok dibentuk oleh indentasi, dengan spasi. Tab adalah galat.
- Baris yang diakhiri `:` tanpa apa pun sesudahnya membuka sebuah blok.
- Satu baris logis hanya berlanjut selama ada kurung yang masih terbuka, seperti di Python.
- `#` memulai komentar hanya bila diikuti spasi, akhir baris, atau `:`, sehingga `#1e1e2e` di dalam blok `style:` adalah sebuah warna.
- Baris `#:` tepat di atas sebuah deklarasi, baris properti, atau anak adalah dokumentasinya. Generator menyalinnya ke dalam Python yang ditulisnya.

```nml
from navml.widgets.dialog.static_text import StaticText

Banner:
    # An ordinary comment: dropped.
    #: The text shown.  Kept: it documents the property.
    property message: ""

    StaticText:
        x: 1
        width: max(0, parent.width - 2)
        text: parent.message
        style:
            bg: #1e1e2e
```

## Impor dan blok akar

Sebuah dokumen menyebutkan tipe-tipenya dengan baris `from ... import ...` Python biasa, yang disalin apa adanya ke modul yang dibangkitkan. `import *` dan `from __future__` ditolak.

Kepala blok akar menyebutkan nama kelasnya. `Name(Base):` diturunkan dari kelas yang diimpor; `Name:` saja diturunkan dari [`Widget`](../../reference/navkit/widget.md#widget).

```nml
from navml.widgets.window import Window

#: A window on the desktop.
NotesWindow(Window):
    title: "Notes"
```

- Blok akar tidak menerima `id`: di setiap ekspresi ia adalah `root`.
- Tulis `Banner:` saja, jangan pernah `Banner(Widget):`; kelas dasar yang disebutkan namanya harus diimpor.
- Tipe sebuah anak harus dapat dibuat tanpa argumen: blok anak dikompilasi menjadi `Type(parent=self)`.

## Anak dan id

Kepala berhuruf awal kapital di dalam sebuah blok adalah widget anak. Sebuah `id` menjadikannya atribut milik akar, yang dapat dicapai dari setiap ekspresi di dokumen itu dan dari bagian Python.

```nml
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label

Prompt:
    Label:
        x: 0
        width: 8
        text: "~Q~uery"
        link: query

    InputLine:
        id: query
        x: 9
        width: max(0, parent.width - 9)
```

- Sebuah id unik di dalam dokumen dan tidak boleh membayangi properti milik akar (`name` adalah `Widget.name`, jadi ditolak).
- Di Python, anak itu adalah `prompt.query`.

## Baris properti

`name: expression` mengisi sebuah properti. Ekspresi yang membaca sesuatu yang reaktif menjadi sebuah **binding**: ekspresi itu dievaluasi lagi setiap kali apa yang dibacanya berubah.

```nml
from navml.widgets.dialog.static_text import StaticText

Status:
    property count: 0

    StaticText:
        id: line
        width: parent.width
        text: "Nothing" if root.count == 0 else str(root.count)
        visible: parent.height > 0
```

Nama di dalam ekspresi diselesaikan dengan urutan berikut:

| Nama | Artinya |
|---|---|
| `self` | widget tempat baris itu berada |
| `parent` | induk widget itu |
| `root` | komponen yang dideklarasikan dokumen |
| properti milik widget itu sendiri (`width`, `text`) | properti tersebut |
| sebuah `id` | anak akar yang bersangkutan |
| selain itu | nama global: builtin atau impor |

Nama polos lebih dulu berarti properti milik widget itu sendiri: di bawah sebuah `Label`, `text` adalah teks label itu meskipun ada `id: text`. Tulis `root.text` untuk mencapai anak tersebut.

Baris yang tidak membaca apa pun yang reaktif adalah penugasan biasa (`width: 11`). Baris yang membaca modul atau objek yang diimpor (`SETTINGS.interface.clock`) diikat, karena nilainya dapat berubah.

## Diisi sekali: `name = expression`

`=` sebagai ganti `:` mengevaluasi ekspresi sekali saja, saat widget dibangun, lalu menugaskan hasilnya. Gunakan untuk properti yang kemudian diubah oleh widget itu sendiri (path sebuah panel, persegi panjang sebuah jendela), yang akan dilarang oleh binding.

```nml
from navml.widgets.window import Window

#: Opens at a fixed place; the user moves it afterwards.
ToolWindow(Window):
    x = 4
    y = 2
    width = 40
    height = 12
    title: "Tools"
```

Menugaskan nilai di atas binding yang masih aktif memunculkan eksepsi, jadi apa pun yang menavigasi sebuah properti tidak boleh mengikatnya.

## Deklarasi

Lima baris direktif mendeklarasikan sesuatu pada kelas akar. Semuanya adalah baris di blok akar.

```nml
from navml.widgets.dialog.input_line import InputLine

Search:
    #: A new reactive property, with its default.
    property case_sensitive: False

    #: A property a stylesheet sets: its default, then the other values allowed.
    style_property icons: auto | none

    #: Another name for a child's property, read and written through.
    alias query: entry.value

    #: Override a plain class attribute the base already has.
    class default_height: 1

    #: An event class this component emits, created in the generated module.
    event Submitted

    InputLine:
        id: entry
        width: parent.width
```

- Nilai `property` berupa ekspresi; tipenya disimpulkan dari nilai bawaan.
- Nilai `style_property` berupa nilai stylesheet, bukan Python: `auto | none`, `0`, `true`.
- Target `alias` berbentuk `id.attribute`, sedalam satu tingkat. Binding yang ditugaskan melalui alias dievaluasi terhadap widget yang memiliki alias itu.
- `class` harus menyebut atribut yang sudah dimiliki kelas dasar, dan nilainya hanya boleh memakai impor.
- `event Submitted` memberi kelas itu sebuah entri `emits` dan nama handler, `on_submitted`. Peristiwa yang dipancarkan oleh bagian Python dideklarasikan di Python saja, tidak pernah di keduanya.

## Handler

`on_<event>: statement` pada sebuah widget adalah handler satu baris. Satu-satunya argumennya adalah `event`; handler ini selalu menghabiskan peristiwanya. `await` diperbolehkan.

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog

AskDialog(Dialog):
    buttons: "none"
    event Picked

    Button:
        id: pick
        x: 2
        y: 2
        width: 11
        height: 2
        text: "~P~ick"
        on_click: await root.emit(Picked())

    Button:
        id: later
        x: 15
        y: 2
        width: 11
        height: 2
        text: "~L~ater"
        on_click: root.close("later")
```

- Sebuah baris hanya boleh menangani peristiwa yang dipancarkan kelas widget itu (`Button` memancarkan `ClickEvent`, jadi `on_click`).
- Apa pun yang lebih panjang dari satu pernyataan menjadi metode di bagian Python, yang dipanggil oleh baris tersebut.
- Untuk memulai kotak dialog dari handler, serahkan ke `spawn`: `on_click: root.spawn(root.edit_link())`. Jangan pernah menunggu (await) kotak dialog di dalam handler.

Setiap anak yang memiliki `id` juga mendapat metode `on_<id>_<event>` untuk setiap peristiwa yang dipancarkan kelasnya. Metode yang dibangkitkan tidak melakukan apa-apa; timpa metode itu di bagian Python:

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog

PathDialog(Dialog):
    Button:
        id: browse
        x: 2
        y: 2
        width: 11
        height: 2
        text: "~B~rowse"
```

```python
# path_dialog.py
from navkit.events import Event
from navml.widgets.dialog.dialog import Dialog


class PathDialog(Dialog):
    async def on_browse_click(self, event: Event) -> bool:
        self.spawn(self.browse())
        return True

    async def browse(self) -> None:
        ...
```

Baris `on_click:` yang eksplisit pada anak itu menggantikan rute `on_browse_click`.

## Bentuk anak sebaris

Kepala sebuah anak dapat membawa properti-propertinya sebagai argumen kata kunci. Masing-masing menjadi baris properti yang diwakilinya, sehingga hasilnya sama dengan bentuk blok. Badan blok masih boleh menyusul.

```nml
from navml.commands import CloseWindow, ZoomWindow
from navml.widgets.menu.menu_item import MenuItem
from navml.widgets.menu.menu_line import MenuLine
from navml.widgets.menu.sub_menu import SubMenu
from navml.widgets.window import Window

ViewerWindow(Window):
    SubMenu: text='~V~iew', after='File'
        id: view_menu
        tooltip: "What the viewer shows"
        MenuItem: text='~Z~oom', command=ZoomWindow, key='Alt-Z'
        MenuLine:
        MenuItem: text='~C~lose', command=CloseWindow
            tooltip: "Close this window"
```

Yang tidak diperbolehkan di kepala: `id=`, `on_*=`, dan blok-blok (`style`, `keys`, `anchors`, `when`). Blok akar tidak memiliki bentuk sebaris.

## `style:`

Blok `style:` pada widget mana pun adalah sekumpulan deklarasi stylesheet khusus untuk widget itu saja. Blok ini diperiksa saat build; `$variables` diselesaikan ketika program berjalan. Lihat [Stylesheet](06-stylesheets.md).

```nml
from navml.widgets.dialog.static_text import StaticText

Footer:
    style:
        bg: $dialog-bg

    StaticText:
        width: parent.width
        text: "Ready"
        style:
            fg: yellow
            bold: true
```

## `keys:`

Hanya pada akar: tabel tombol milik komponen, dari spesifikasi tombol ke perintah.

```nml
from navml.commands import CloseWindow, ZoomWindow
from navml.widgets.window import Window

LogWindow(Window):
    keys:
        escape: CloseWindow
        f5: ZoomWindow
        ctrl+k z: ZoomWindow
```

`ctrl+k z` adalah akord (chord): dua tombol berturut-turut. Lihat [Peristiwa, perintah dan tombol](05-events-commands-keys.md).

## `commands:`

Hanya pada akar: perintah-perintah yang ditangani komponen ini, masing-masing satu pernyataan. Baris `enabled:` dan `checked:` di bawah sebuah perintah menyatakan kapan perintah itu dapat dijalankan dan apakah menu memberinya tanda centang.

```nml
from navml.commands import ZoomWindow
from navml.widgets.dialog.commands import Clear
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.window import Window

EditorWindow(Window):
    commands:
        ZoomWindow: root.toggle_zoom()
            checked: root.zoomed
        Clear: root.entry.value = ""
            enabled: root.entry.value != ""

    InputLine:
        id: entry
        x: 1
        y: 1
        width: max(0, parent.width - 2)
```

Setiap baris dikompilasi menjadi metode yang menerima perintah tersebut (`on_zoom_window`, `on_clear`). Handler yang memerlukan lebih dari satu pernyataan, atau harus menolak perintahnya, tetap di Python.

## `anchors:`

Tempat sebuah widget berada, dinyatakan sebagai tepi-tepi. Proses build mengubahnya menjadi binding `x`/`y`/`width`/`height`.

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.dialog.static_text import StaticText

Picker:
    StaticText:
        id: heading
        anchors:
            left: 1
            right: 1
            top: 0
        text: "Pick one"

    ListViewer:
        id: list
        anchors:
            left: 1
            right: 1
            below: heading + 1
            bottom: 3

    Button:
        id: ok
        width: 11
        height: 2
        anchors:
            center: horizontal
            bottom: 0
        text: "O~K~"
```

| Kunci | Artinya |
|---|---|
| `left`, `top` | jarak dari tepi awal induk |
| `right`, `bottom` | jarak dari tepi akhir induk; bila sendirian, widget mempertahankan ukurannya |
| `after: id + gap`, `below: id + gap` | sejauh itu melewati tepi akhir sebuah saudara |
| `before: id + gap`, `above: id + gap` | sejauh itu sebelum tepi awal sebuah saudara |
| awal dan akhir pada satu sumbu | merentang di antara keduanya |
| `fill: N` | keempat jarak sekaligus |
| `center: horizontal`, `vertical`, `both` | di tengah induk |

Sisi yang sudah ditambatkan tidak boleh juga ditulis sebagai baris properti. Anak-anak sebuah layout ditempatkan oleh layout itu dan tidak menerima anchors.

## Blok `when`

`when CONDITION:` memuat baris-baris properti (dan paling banyak satu blok `anchors:`) yang menggantikan milik widget itu sendiri selama kondisinya terpenuhi. Setiap baris yang digantikannya juga harus ditulis di luar blok itu.

```nml
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.radio_buttons import RadioButtons

Choice:
    Label:
        x: 2
        y: 1
        width: 14
        when parent.width < 60:
            y: 2
        text: "~M~ode"
        link: mode

    RadioButtons:
        id: mode
        x: 18
        y: 1
        width: max(0, parent.width - 20)
        height: 1
        when parent.width < 60:
            x: 2
            y: 3
            width: max(0, parent.width - 4)
            height: 2
        items: ["~F~ast", "~S~afe"]
```

Bila ada beberapa blok `when`: yang pertama kondisinya terpenuhi yang menang.

## Nama yang dicadangkan

- `self`, `root`, `parent` dan `event` mempunyai arti di setiap ekspresi; tidak ada id, properti, atau impor yang boleh memakainya.
- `when` adalah kata kunci; tidak ada properti atau id yang boleh bernama demikian.
- Segala sesuatu yang ditulis generator untuk dirinya sendiri diawali `_`, jadi nama lain bebas dipakai.

## Teks tampilan diterjemahkan

Literal string yang diberikan ke `text`, `title`, `label_text`, `items` atau `prompt` diterjemahkan secara otomatis dan mengikuti pergantian bahasa. String pada properti lain (`key:`, `history_id:`) adalah nama dan tetap seperti yang ditulis. Lihat [Terjemahan dan teks kanan ke kiri](13-i18n.md).
