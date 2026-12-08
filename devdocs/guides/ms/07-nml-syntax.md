<!-- source: a4f4642c6a46 -->
# Bahasa `.nml`

Dokumen `.nml` mengisytiharkan satu kelas widget: sifatnya, anak-anaknya dan cara ia diletakkan, serta reaksi satu
baris terhadap peristiwa. Proses binaan menukarkannya kepada Python (lihat [Komponen](08-components.md)). Sintaksnya
berasaskan inden, seperti Kivy; modelnya seperti QML: pokok widget yang nilai sifatnya ialah ungkapan yang sentiasa
dikemas kini.

## Dokumen lengkap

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

Dari atas ke bawah: import Python, ulasan dokumentasi `#:`, blok akar yang menamakan kelas dan kelas asasnya, satu
sifat yang diisytiharkan, tiga baris yang menetapkan sifat yang diisytiharkan oleh kelas asas, kemudian tiga anak,
masing-masing dengan bloknya sendiri.

## Peraturan leksikal

- Blok dibentuk oleh inden, dengan ruang. Tab ialah ralat.
- Baris yang berakhir dengan `:` tanpa apa-apa selepasnya membuka blok.
- Baris logik bersambung hanya selagi ada kurungan yang terbuka, seperti dalam Python.
- `#` memulakan ulasan hanya apabila diikuti oleh ruang, hujung baris atau `:`, jadi `#1e1e2e` dalam blok `style:`
  ialah warna.
- Baris `#:` betul-betul di atas pengisytiharan, baris sifat atau anak ialah dokumentasinya. Penjana menyalinnya ke
  dalam Python yang ditulisnya.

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

## Import dan blok akar

Dokumen menamakan jenisnya dengan baris Python biasa `from ... import ...`, yang disalin sebagaimana adanya ke dalam
modul yang dijana. `import *` dan `from __future__` ditolak.

Kepala blok akar menamakan kelas. `Name(Base):` diterbitkan daripada kelas yang diimport; `Name:` sahaja diterbitkan
daripada [`Widget`](../../reference/navkit/widget.md#widget).

```nml
from navml.widgets.window import Window

#: A window on the desktop.
NotesWindow(Window):
    title: "Notes"
```

- Blok akar tidak mengambil `id`: ia ialah `root` dalam setiap ungkapan.
- Tulis `Banner:` sahaja, jangan sekali-kali `Banner(Widget):`; kelas asas yang dinamakan mesti diimport.
- Jenis anak mesti boleh dibina tanpa argumen: blok anak dikompil menjadi `Type(parent=self)`.

## Anak dan id

Kepala berhuruf besar di dalam blok ialah widget anak. `id` menjadikannya atribut akar, yang boleh dicapai dari setiap
ungkapan dalam dokumen dan dari separuh Python.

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

- Id adalah unik dalam dokumen dan tidak boleh membayangi sifat akar (`name` ialah `Widget.name`, jadi ia ditolak).
- Dalam Python, anak itu ialah `prompt.query`.

## Baris sifat

`name: expression` menetapkan sifat. Ungkapan yang membaca apa-apa yang reaktif menjadi **ikatan**: ia dinilai semula
setiap kali apa yang dibacanya berubah.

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

Nama dalam ungkapan diselesaikan mengikut urutan ini:

| Nama | Maksud |
|---|---|
| `self` | widget tempat baris itu berada |
| `parent` | induk widget itu |
| `root` | komponen yang diisytiharkan oleh dokumen |
| sifat widget itu sendiri (`width`, `text`) | sifat itu |
| `id` | anak akar itu |
| apa-apa yang lain | global: fungsi terbina dalam atau import |

Nama tunggal bermaksud sifat widget itu sendiri dahulu: di bawah `Label`, `text` ialah kapsyen label itu walaupun ada
`id: text`. Tulis `root.text` untuk mencapai anak itu.

Baris yang tidak membaca apa-apa yang reaktif ialah umpukan biasa (`width: 11`). Baris yang membaca modul atau objek
yang diimport (`SETTINGS.interface.clock`) diikat, kerana nilai itu boleh berubah.

## Tetapkan sekali: `name = expression`

`=` dan bukan `:` menilai ungkapan sekali, semasa widget dibina, dan mengumpukkan hasilnya. Gunakannya untuk sifat
yang kemudiannya diubah oleh widget itu sendiri (laluan panel, segi empat tetingkap), yang tidak dibenarkan oleh
ikatan.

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

Mengumpukkan nilai ke atas ikatan yang masih hidup menimbulkan ralat, jadi apa-apa yang menavigasi sesuatu sifat
tidak boleh mengikatnya.

## Pengisytiharan

Lima baris arahan mengisytiharkan sesuatu pada kelas akar. Semuanya ialah baris blok akar.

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

- Nilai `property` ialah ungkapan; jenisnya disimpulkan daripada nilai lalai.
- Nilai `style_property` ialah nilai helaian gaya, bukan Python: `auto | none`, `0`, `true`.
- Sasaran `alias` ialah `id.attribute`, sedalam satu aras. Ikatan yang diumpukkan melalui alias dinilai terhadap
  widget yang membuat alias itu.
- `class` mesti menamakan atribut yang sudah ada pada kelas asas, dan nilainya hanya boleh menggunakan import.
- `event Submitted` memberi kelas itu entri `emits` dan nama pengendali, `on_submitted`. Peristiwa yang dipancarkan
  oleh separuh Python diisytiharkan dalam Python, tidak sekali-kali dalam kedua-duanya.

## Pengendali

`on_<event>: statement` pada widget ialah pengendali satu baris. Satu-satunya argumennya ialah `event`; ia sentiasa
menggunakan peristiwa itu. `await` dibenarkan.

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

- Sesuatu baris hanya boleh mengendalikan peristiwa yang dipancarkan oleh kelas widget itu (`Button` memancarkan
  `ClickEvent`, maka `on_click`).
- Apa-apa yang lebih panjang daripada satu pernyataan ialah kaedah dalam separuh Python, yang dipanggil oleh baris
  itu.
- Untuk memulakan kotak dialog dari pengendali, serahkannya kepada `spawn`: `on_click: root.spawn(root.edit_link())`.
  Jangan sekali-kali menunggu (await) kotak dialog di dalam pengendali.

Setiap anak yang mempunyai `id` juga mendapat kaedah `on_<id>_<event>` bagi setiap peristiwa yang dipancarkan oleh
kelasnya. Kaedah yang dijana tidak melakukan apa-apa; tindihnya dalam separuh Python:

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

Baris `on_click:` yang eksplisit pada anak itu menggantikan laluan `on_browse_click`.

## Bentuk anak sebaris

Kepala anak boleh membawa sifatnya sebagai argumen kata kunci. Setiap satu menjadi baris sifat yang diwakilinya, jadi
hasilnya sama dengan bentuk blok. Badan masih boleh menyusul.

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

Tidak dibenarkan pada kepala: `id=`, `on_*=`, dan blok-blok (`style`, `keys`, `anchors`, `when`). Blok akar tidak
mempunyai bentuk sebaris.

## `style:`

Blok `style:` pada mana-mana widget ialah set pengisytiharan helaian gaya untuk widget itu sahaja. Ia disemak semasa
binaan; `$variables` diselesaikan semasa program berjalan. Lihat [Helaian gaya](06-stylesheets.md).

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

Pada akar sahaja: jadual kekunci komponen, daripada spesifikasi kekunci kepada arahan.

```nml
from navml.commands import CloseWindow, ZoomWindow
from navml.widgets.window import Window

LogWindow(Window):
    keys:
        escape: CloseWindow
        f5: ZoomWindow
        ctrl+k z: ZoomWindow
```

`ctrl+k z` ialah kord: dua kekunci berturut-turut. Lihat [Peristiwa, arahan dan kekunci](05-events-commands-keys.md).

## `commands:`

Pada akar sahaja: arahan yang dikendalikan oleh komponen ini, satu pernyataan setiap satu. Baris `enabled:` dan
`checked:` di bawah sesuatu arahan menyatakan bila ia boleh dijalankan dan sama ada menu menandakannya.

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

Setiap baris dikompil menjadi kaedah yang menerima arahan itu (`on_zoom_window`, `on_clear`). Pengendali yang
memerlukan lebih daripada satu pernyataan, atau yang mesti menolak arahan itu, kekal dalam Python.

## `anchors:`

Tempat widget terletak, dinyatakan sebagai tepi. Proses binaan menukarkannya kepada ikatan `x`/`y`/`width`/`height`.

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

| Kunci | Maksud |
|---|---|
| `left`, `top` | jarak ke dalam dari tepi permulaan induk |
| `right`, `bottom` | jarak ke dalam dari tepi penghujung induk; jika bersendirian, widget mengekalkan saiznya |
| `after: id + gap`, `below: id + gap` | sejauh itu melepasi tepi penghujung adik-beradik |
| `before: id + gap`, `above: id + gap` | sejauh itu sebelum tepi permulaan adik-beradik |
| tepi permulaan dan tepi penghujung pada satu paksi | regangkan di antara keduanya |
| `fill: N` | keempat-empat jarak ke dalam |
| `center: horizontal`, `vertical`, `both` | di tengah-tengah induk |

Sisi yang dilabuhkan tidak boleh juga ditulis sebagai baris sifat. Anak sesuatu susun atur diletakkan oleh susun atur
itu dan tidak mengambil sauh (anchors).

## Blok `when`

`when CONDITION:` mengandungi baris sifat (dan paling banyak satu blok `anchors:`) yang menggantikan baris widget itu
sendiri selagi syaratnya benar. Setiap baris yang digantikannya mesti juga ditulis di luarnya.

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

Jika ada beberapa blok `when`: blok pertama yang syaratnya benar menang.

## Nama terpelihara

- `self`, `root`, `parent` dan `event` mempunyai maksud dalam setiap ungkapan; tiada id, sifat atau import boleh
  mengambilnya.
- `when` ialah kata kunci; tiada sifat atau id boleh dinamakan begitu.
- Semua yang ditulis oleh penjana untuk dirinya sendiri bermula dengan `_`, jadi mana-mana nama lain bebas digunakan.

## Kapsyen diterjemahkan

Literal rentetan yang diberikan kepada `text`, `title`, `label_text`, `items` atau `prompt` diterjemahkan secara
automatik dan mengikut pertukaran bahasa. Rentetan sifat lain (`key:`, `history_id:`) ialah nama dan kekal seperti
yang ditulis. Lihat [Terjemahan dan teks kanan-ke-kiri](13-i18n.md).
