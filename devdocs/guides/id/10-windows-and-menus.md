<!-- source: 805c5d2b0d41 -->
# Jendela dan menu

Jendela berada di atas sebuah [`Desktop`](../../reference/navml/widgets/desktop/desktop.md#desktop), saling
bertumpang tindih, masing-masing sebuah [`Window`](../../reference/navml/widgets/window/window.md#window) yang dapat
diseret, diubah ukurannya, diperbesar, dan ditutup oleh pengguna. Menu adalah pohon widget entri tak terlihat yang
ditampilkan oleh sebuah [`MenuBar`](../../reference/navml/widgets/menu/menu_bar/menu_bar.md#menubar) atau sebuah
[`PopupMenu`](../../reference/navml/widgets/menu/popup_menu/popup_menu.md#popupmenu).

## Jendela dalam markup

```nml
from navml.commands import CloseWindow
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.window import Window

#: A list of bookmarks, in a window of its own.
BookmarkWindow(Window):
    title: "Bookmarks"
    help_topic: "bookmarks.md"
    x = 10
    y = 3
    width = 40
    height = 15
    min_width: 24
    first_focus: list

    keys:
        escape: CloseWindow

    ListViewer:
        id: list
        framed: False
        anchors:
            fill: 1
```

- **Persegi panjangnya adalah state.** Menyeret, mengubah ukuran, dan memperbesar menetapkan `x`, `y`, `width`, dan
  `height`, jadi berikan nilai awalnya dengan `=`, jangan pernah dengan binding.
- `first_focus` menyebutkan kontrol yang menerima keyboard setiap kali jendela menjadi aktif.
- `zoomable`, `resizable`, `closable`, dan `tileable` (semuanya aktif secara bawaan) mematikan bagian-bagian bingkai
  jendela.
- `zoomed = True` membukanya dengan memenuhi desktop.

## Membuka, menaikkan, dan menutup

```python
from navml.widgets import Desktop, Window

desktop = Desktop()
notes = desktop.open(Window(title="Notes", x=2, y=1, width=30, height=10))
log = desktop.open(Window(title="Log", x=10, y=4, width=30, height=10))

desktop.active_window          # log: the last opened is on top
desktop.activate(notes)        # bring notes forward with its keyboard
desktop.windows()              # bottom to top
desktop.window_numbered(1)     # notes: Win+1 / Alt+Shift+F1
notes.close()                  # off the desktop; the next one is activated
```

| Panggilan | Fungsinya |
|---|---|
| [`Desktop.open(window)`](../../reference/navml/widgets/desktop/desktop.md#desktopopen) | menambahkannya di paling atas, memberinya nomor, memberinya keyboard |
| [`Desktop.activate(window)`](../../reference/navml/widgets/desktop/desktop.md#desktopactivate) | menaikkannya dan mengembalikan keyboard ke kontrol yang tadinya memegangnya |
| [`Window.move_to(x, y)`](../../reference/navml/widgets/window/window.md#windowmove_to), [`resize_to(w, h)`](../../reference/navml/widgets/window/window.md#windowresize_to), [`locate(x, y, w, h)`](../../reference/navml/widgets/window/window.md#windowlocate) | menempatkannya, tetap di dalam desktop dan tidak lebih kecil dari ukuran minimumnya |
| [`Window.toggle_zoom()`](../../reference/navml/widgets/window/window.md#windowtoggle_zoom) | memenuhi desktop, atau kembali |
| [`Window.begin_move()`](../../reference/navml/widgets/window/window.md#windowbegin_move) | Ctrl+F5: panah memindahkan, Shift+panah mengubah ukuran, Enter mempertahankan, Esc membatalkan |
| [`Desktop.tile()`](../../reference/navml/widgets/desktop/desktop.md#desktoptile), [`cascade()`](../../reference/navml/widgets/desktop/desktop.md#desktopcascade), [`close_all()`](../../reference/navml/widgets/desktop/desktop.md#desktopclose_all) | *Jendela > Ubin*, *Bertumpuk*, *Tutup semua* |
| [`Window.request_close()`](../../reference/navml/widgets/window/window.md#windowrequest_close) | menutup seperti yang diminta pengguna: bertanya dulu jika jendela harus bertanya |
| [`Window.close()`](../../reference/navml/widgets/window/window.md#windowclose) | menutup sekarang, tanpa pertanyaan |

`Desktop.open_windows` adalah tuple reaktif berisi jendela-jendela, yang diganti setiap kali sebuah jendela dibuka
atau ditutup; ikat (bind) ke sana untuk menampilkan semuanya. *Jendela > Daftar* (Alt+0) adalah perintah
`WindowManager`, yang dijalankan oleh desktop; perintah itu mencantumkan setiap jendela menurut
[`list_name()`](../../reference/navml/widgets/window/window.md#windowlist_name), yang boleh di-override oleh sebuah
jendela.

Tombol milik desktop sendiri: Ctrl+F5 ukuran/pindah, Alt+Z perbesar, F9/Shift+F9 berikutnya/sebelumnya, Ctrl+F4
tutup, Alt+0 daftar.

## Bertanya sebelum menutup

Jendela yang memiliki sesuatu yang bisa hilang menyatakannya di
[`must_ask()`](../../reference/navml/widgets/window/window.md#windowmust_ask), yang sinkron, dan bertanya di
[`ask_to_close()`](../../reference/navml/widgets/window/window.md#windowask_to_close), yang boleh menampilkan kotak
dialog. Ikon tutup, Ctrl+F4, *Tutup semua*, dan keluar dari program semuanya melewati keduanya.

<!-- test -->
```python
from navkit.application import Application
from navkit.events import KeyEvent
from navkit.widget import Widget
from navml.widgets import Desktop, Dialog, Window
from navigator.testing import FakeTerminal, Until, run_app


class Notes(Window):
    def __init__(self, **kwargs) -> None:
        super().__init__(**kwargs)
        self.changed = True

    def must_ask(self) -> bool:
        return self.changed

    async def ask_to_close(self) -> bool:
        answer = await Dialog(
            title=self.title, prompt="Discard the changes?", buttons="yes-no"
        ).execute(self.application)
        return answer is True


root = Widget()
desktop = Desktop(parent=root)
desktop.fill_parent()
app = Application(root, terminal=FakeTerminal(80, 24))

notes = desktop.open(Notes(title="One", x=2, y=1, width=30, height=10))
other = desktop.open(Window(title="Two", x=10, y=4, width=30, height=10))
assert [w.number for w in desktop.windows()] == [1, 2]

desktop.tile()                       # one above the other
assert (notes.y, other.y) == (0, 12)

desktop.activate(notes)
run_app(app, [
    KeyEvent(key="f4", ctrl=True),   # Ctrl+F4: close the active window
    Until(lambda app: isinstance(app.modal, Dialog)),
    KeyEvent(key="enter"),           # Yes
    Until(lambda app: notes not in desktop.windows()),
])
assert desktop.active_window is other and other.number == 1
```

## Bilah menu dalam markup

Menu ditulis sebagai pohon. `SubMenu` membuka sebuah kotak, `MenuItem` meminta sebuah perintah, `MenuLine` adalah
pemisah. Bentuk inline menjaga setiap entri dalam satu baris:

```nml
from navml.commands import CascadeWindows, CloseWindow, NextWindow, TileWindows, WindowManager, ZoomWindow
from navml.widgets.menu.menu_bar import MenuBar
from navml.widgets.menu.menu_item import MenuItem
from navml.widgets.menu.menu_line import MenuLine
from navml.widgets.menu.sub_menu import SubMenu

#: The application's menu.
MainMenu(MenuBar):
    SubMenu: text='~W~indow'
        id: window
        tooltip: "Arrange and switch windows"
        MenuItem: text='~Z~oom', command=ZoomWindow
        MenuItem: text='~N~ext', command=NextWindow
        MenuLine:
        MenuItem: text='~T~ile', command=TileWindows
        MenuItem: text='C~a~scade', command=CascadeWindows
        SubMenu: text='~M~ore'
            id: window_more
            MenuItem: text='~L~ist...', command=WindowManager, key='Alt-0'
        MenuLine:
        MenuItem: text='~C~lose', command=CloseWindow
            tooltip: "Close the active window"
```

- Butir yang perintahnya saat ini tidak dapat dijalankan oleh siapa pun tampil abu-abu; butir tanpa `command` selalu
  abu-abu.
- `key` hanya ditampilkan selama tidak ada tabel tombol yang mengikat perintah itu; tombol yang terikat dibaca dari
  binding-nya.
- `tooltip` tampil di atas menu yang terbuka; `help_topic` adalah apa yang ditampilkan F1 selama entri itu disorot.
- Tanda ✓ di samping sebuah butir adalah `checks()` milik perintahnya (baris `checked:` dalam blok `commands:`);
  `ticked: True` mencentangnya apa pun keadaannya.
- Berikan `id` pada setiap submenu: dengan itulah Python menemukannya (`main_menu.window`).

## Menu milik jendela

`SubMenu` yang menjadi anak sebuah jendela bergabung ke bilah menu selama jendela itu aktif, ditempatkan menurut
`after`/`before` (keterangan bilah dalam bahasa Inggris). `local_menu` menjadikan menu yang sama sebagai menu klik
kanan dan Shift+F10 jendela itu:

```nml
from navml.commands import CloseWindow, ZoomWindow
from navml.widgets.menu.menu_item import MenuItem
from navml.widgets.menu.menu_line import MenuLine
from navml.widgets.menu.sub_menu import SubMenu
from navml.widgets.window import Window

GameWindow(Window):
    title: "Game"
    local_menu: game_menu

    SubMenu: text='~G~ame', after='File'
        id: game_menu
        tooltip: "This window's commands"
        MenuItem: text='~Z~oom', command=ZoomWindow
        MenuLine:
        MenuItem: text='~C~lose', command=CloseWindow
```

Bilah menu menampilkan menu semacam itu ketika
[`context`](../../reference/navml/widgets/menu/menu_bar/menu_bar.md#menubarcontext)-nya adalah jendela tersebut;
Navigator mengikatnya ke jendela aktif desktop.

## Menu dari Python

`MenuBar` dan `SubMenu` berbagi metode
[`MenuContainer`](../../reference/navml/widgets/menu/sub_menu/sub_menu.md#menucontainer). Sebuah jangkar (`before=`,
`after=`, `remove_entry`) adalah sebuah entri, keterangan bahasa Inggrisnya tanpa tilde, atau sebuah perintah.

<!-- test -->
```python
from navkit.commands import Command
from navml.widgets import MenuBar


class Greet(Command):
    title = "Greet"


bar = MenuBar()
file = bar.add_submenu("~F~ile")
file.add_item("~O~pen", key="F3")
file.add_line()
file.add_item("~Q~uit")
file.add_item("~G~reet", Greet, before="Quit")

assert [getattr(e, "text", "---") for e in file.entries()] == ["~O~pen", "---", "~G~reet", "~Q~uit"]
assert bar.item_for(Greet).text == "~G~reet"
assert [e.text for e in bar.path_to(Greet)] == ["~F~ile", "~G~reet"]

file.entry("Open").disabled = True    # greyed whatever its command says
file.entry("Quit").hidden = True      # left out of the box
file.move_entry(Greet, after="Open")
file.remove_entry(Greet)
```

## Menu popup

Sebuah [`PopupMenu`](../../reference/navml/widgets/menu/popup_menu/popup_menu.md#popupmenu) menampilkan satu `SubMenu`
di mana saja dan menjawab dengan `MenuItem` yang dipilih, atau `None`. Seperti kotak dialog, menu ini dimulai dengan
`spawn` dan di-await di sana.

<!-- test -->
```python
from navkit.application import Application
from navkit.events import KeyEvent
from navkit.widget import Widget
from navml.widgets import PopupMenu, SubMenu
from navigator.testing import FakeTerminal, Until, run_app

sort = SubMenu()
for caption in ("By ~n~ame", "By ~s~ize", "By ~d~ate"):
    sort.add_item(caption)       # no command: a choice, never greyed

chosen = []


async def pick(app: Application) -> None:
    item = await PopupMenu(sort, 5, 2, title="Sort").execute(app)
    chosen.append(item.text if item is not None else None)


app = Application(Widget(), terminal=FakeTerminal(60, 16))
run_app(app, [
    lambda app: app.spawn(pick(app)),
    KeyEvent(key="s", char="s"),
    Until(lambda app: chosen),
])
assert chosen == ["By ~s~ize"]
```

## Menu konteks

Klik kanan, tombol Menu, atau Shift+F10 membuka menu konteks sebuah widget. Jendela mendapatkannya dari `local_menu`.
Widget lain mana pun memakai mixin
[`ContextMenuHost`](../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenuhost) dan memiliki anak
[`ContextMenu`](../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenu), yang tidak pernah
bergabung ke bilah menu:

```python
from navml.widgets import ContextMenu, ContextMenuHost, ListViewer
from navml.widgets.dialog.commands import ClipboardCopy


class FileList(ContextMenuHost, ListViewer):
    def __init__(self, **kwargs) -> None:
        super().__init__(**kwargs)
        menu = ContextMenu(parent=self)
        menu.add_item("~C~opy", ClipboardCopy)

    def prepare_context(self, x: int, y: int) -> None:
        index = self.index_at(x, y)          # move to the row clicked first
        if index is not None:
            self.cursor = index
```

Perintah yang dipilih dijalankan dari host, bukan dari apa pun yang sedang memegang keyboard. Override
[`context_menu()`](../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenuhostcontext_menu) untuk
membangun menu yang bergantung pada apa yang ada di bawah penunjuk tetikus.

## Palet perintah

Alt+Shift+P membuka palet perintah Navigator: setiap `MenuItem` yang aktif maupun abu-abu yang memiliki perintah,
dilihat dari tempat keyboard berada, ditambah setiap perintah berjudul yang diikat oleh tabel tombol di sana. Perintah
baru tidak memerlukan apa pun lagi untuk muncul: butir menu atau tombol pintas dengan `title` sudah cukup.
