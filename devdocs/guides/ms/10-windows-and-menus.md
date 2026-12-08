<!-- source: 805c5d2b0d41 -->
# Tetingkap dan menu

Tetingkap berada pada sebuah [`Desktop`](../../reference/navml/widgets/desktop/desktop.md#desktop), saling bertindih, setiap satunya sebuah [`Window`](../../reference/navml/widgets/window/window.md#window) yang boleh diseret, diubah saiz, dizum dan ditutup oleh pengguna. Menu ialah pepohon widget entri yang tidak kelihatan, yang ditunjukkan oleh sebuah [`MenuBar`](../../reference/navml/widgets/menu/menu_bar/menu_bar.md#menubar) atau [`PopupMenu`](../../reference/navml/widgets/menu/popup_menu/popup_menu.md#popupmenu).

## Tetingkap dalam penanda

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

- **Segi empat tepat itu ialah keadaan (state).** Seretan, ubah saiz dan zum memberikan nilai kepada `x`, `y`, `width` dan `height`, jadi berikan nilai permulaannya dengan `=`, jangan sekali-kali dengan ikatan.
- `first_focus` menamakan kawalan yang menerima papan kekunci setiap kali tetingkap menjadi aktif.
- `zoomable`, `resizable`, `closable` dan `tileable` (semuanya hidup secara lalai) mematikan bahagian bingkai tetingkap.
- `zoomed = True` membukanya memenuhi desktop.

## Membuka, menaikkan dan menutup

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

| Panggilan | Fungsi |
|---|---|
| [`Desktop.open(window)`](../../reference/navml/widgets/desktop/desktop.md#desktopopen) | menambahnya di atas, memberinya nombor, memberinya papan kekunci |
| [`Desktop.activate(window)`](../../reference/navml/widgets/desktop/desktop.md#desktopactivate) | menaikkannya dan mengembalikan papan kekunci kepada kawalan yang memegangnya tadi |
| [`Window.move_to(x, y)`](../../reference/navml/widgets/window/window.md#windowmove_to), [`resize_to(w, h)`](../../reference/navml/widgets/window/window.md#windowresize_to), [`locate(x, y, w, h)`](../../reference/navml/widgets/window/window.md#windowlocate) | meletakkannya, dikekalkan di dalam desktop dan tidak lebih kecil daripada saiz minimumnya |
| [`Window.toggle_zoom()`](../../reference/navml/widgets/window/window.md#windowtoggle_zoom) | memenuhi desktop, atau kembali semula |
| [`Window.begin_move()`](../../reference/navml/widgets/window/window.md#windowbegin_move) | Ctrl+F5: anak panah menggerakkan, Shift+anak panah mengubah saiz, Enter mengekalkan, Esc membatalkan |
| [`Desktop.tile()`](../../reference/navml/widgets/desktop/desktop.md#desktoptile), [`cascade()`](../../reference/navml/widgets/desktop/desktop.md#desktopcascade), [`close_all()`](../../reference/navml/widgets/desktop/desktop.md#desktopclose_all) | *Tetingkap > Jubin*, *Lata*, *Tutup semua* |
| [`Window.request_close()`](../../reference/navml/widgets/window/window.md#windowrequest_close) | menutup seperti yang diminta pengguna: bertanya dahulu jika tetingkap perlu bertanya |
| [`Window.close()`](../../reference/navml/widgets/window/window.md#windowclose) | menutup sekarang, tanpa soalan |

`Desktop.open_windows` ialah tuple reaktif berisi tetingkap, yang diganti apabila satu tetingkap dibuka atau ditutup; ikat kepadanya untuk menunjukkan semuanya. *Tetingkap > Senarai* (Alt+0) ialah arahan `WindowManager`, yang dijalankan oleh desktop; ia menyenaraikan setiap tetingkap mengikut [`list_name()`](../../reference/navml/widgets/window/window.md#windowlist_name), yang boleh ditindih (override) oleh tetingkap.

Kekunci desktop sendiri: Ctrl+F5 saiz/alih, Alt+Z zum, F9/Shift+F9 seterusnya/sebelumnya, Ctrl+F4 tutup, Alt+0 senarai.

## Bertanya sebelum menutup

Tetingkap yang ada sesuatu untuk hilang menyatakannya dalam [`must_ask()`](../../reference/navml/widgets/window/window.md#windowmust_ask), yang segerak, dan bertanya dalam [`ask_to_close()`](../../reference/navml/widgets/window/window.md#windowask_to_close), yang boleh menunjukkan kotak dialog. Ikon tutup, Ctrl+F4, *Tutup semua* dan keluar daripada program semuanya melalui kedua-duanya.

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

## Bar menu dalam penanda

Menu ditulis sebagai pepohon. `SubMenu` membuka sebuah kotak, `MenuItem` meminta arahan, `MenuLine` ialah pemisah. Bentuk sebaris mengekalkan setiap entri pada satu baris:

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

- Item yang arahannya tidak dapat dijalankan oleh apa-apa pada masa ini dikelabukan; item tanpa `command` sentiasa dikelabukan.
- `key` ditunjukkan hanya selagi tiada jadual kekunci yang mengikat arahan itu; kekunci yang terikat dibaca daripada ikatannya.
- `tooltip` ditunjukkan di atas menu yang terbuka; `help_topic` ialah apa yang ditunjukkan oleh F1 semasa entri itu diserlahkan.
- Tanda ✓ di sebelah item ialah `checks()` arahan itu (baris `checked:` dalam blok `commands:`); `ticked: True` menandakannya tanpa mengira apa-apa.
- Berikan setiap submenu sebuah `id`: begitulah Python menemuinya (`main_menu.window`).

## Menu tetingkap sendiri

`SubMenu` yang menjadi anak sebuah tetingkap menyertai bar selagi tetingkap itu aktif, diletakkan mengikut `after`/`before` (kapsyen bar dalam bahasa Inggeris). `local_menu` menjadikan menu yang sama menu klik kanan dan Shift+F10nya:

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

Bar menunjukkan menu sedemikian apabila [`context`](../../reference/navml/widgets/menu/menu_bar/menu_bar.md#menubarcontext)nya ialah tetingkap itu; Navigator mengikatnya kepada tetingkap aktif desktop.

## Menu dari Python

`MenuBar` dan `SubMenu` berkongsi kaedah [`MenuContainer`](../../reference/navml/widgets/menu/sub_menu/sub_menu.md#menucontainer). Sauh (`before=`, `after=`, `remove_entry`) ialah sebuah entri, kapsyen Inggerisnya tanpa tilde, atau sebuah arahan.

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

## Menu timbul

Sebuah [`PopupMenu`](../../reference/navml/widgets/menu/popup_menu/popup_menu.md#popupmenu) menunjukkan satu `SubMenu` di mana-mana sahaja dan menjawab dengan `MenuItem` yang dipilih, atau `None`. Seperti kotak dialog, ia dimulakan dengan `spawn` dan ditunggu (await) di situ.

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

Klik kanan, kekunci Menu atau Shift+F10 membuka menu konteks sebuah widget. Tetingkap mendapatkannya daripada `local_menu`. Widget lain mencampurkan (mix in) [`ContextMenuHost`](../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenuhost) dan memegang anak [`ContextMenu`](../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenu), yang tidak pernah menyertai bar:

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

Arahan yang dipilih dijalankan dari hos, bukan dari apa sahaja yang memegang papan kekunci. Tindih [`context_menu()`](../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenuhostcontext_menu) untuk membina menu yang bergantung pada apa yang berada di bawah penuding.

## Palet arahan

Alt+Shift+P membuka palet arahan Navigator: setiap `MenuItem` yang mempunyai arahan, sama ada didayakan atau dikelabukan, dari tempat papan kekunci berada, serta setiap arahan bertajuk yang diikat oleh jadual kekunci di situ. Arahan baharu tidak memerlukan apa-apa tambahan untuk muncul: item menu atau kekunci pintas dengan `title` sudah memadai.
