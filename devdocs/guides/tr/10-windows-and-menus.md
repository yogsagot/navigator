<!-- source: 805c5d2b0d41 -->
# Pencereler ve menüler

Pencereler bir [`Desktop`](../../reference/navml/widgets/desktop/desktop.md#desktop) üzerinde, birbirleriyle örtüşerek
yaşar; her biri kullanıcının sürükleyebildiği, boyutlandırabildiği, büyütebildiği ve kapatabildiği bir
[`Window`](../../reference/navml/widgets/window/window.md#window)'dur. Menüler, bir
[`MenuBar`](../../reference/navml/widgets/menu/menu_bar/menu_bar.md#menubar) ya da bir
[`PopupMenu`](../../reference/navml/widgets/menu/popup_menu/popup_menu.md#popupmenu) tarafından gösterilen, görünmez
öğe widget'larından oluşan ağaçlardır.

## İşaretlemede bir pencere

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

- **Dikdörtgen durumdur.** Sürükleme, boyutlandırma ve büyütme `x`, `y`, `width` ve `height` değerlerine atama yapar;
  bu yüzden onlara başlangıç değerlerini hiçbir zaman bir bağlamayla değil, `=` ile verin.
- `first_focus`, pencere her etkin olduğunda klavyenin gideceği denetim öğesini belirtir.
- `zoomable`, `resizable`, `closable` ve `tileable` (hepsi varsayılan olarak açık) pencere çerçevesinin parçalarını
  kapatır.
- `zoomed = True` pencereyi masaüstünü dolduracak şekilde açar.

## Açmak, öne getirmek ve kapatmak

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

| Çağrı | Ne yapar |
|---|---|
| [`Desktop.open(window)`](../../reference/navml/widgets/desktop/desktop.md#desktopopen) | en üste ekler, numaralandırır, klavyeyi ona verir |
| [`Desktop.activate(window)`](../../reference/navml/widgets/desktop/desktop.md#desktopactivate) | öne getirir ve klavyeyi daha önce tutan denetim öğesine geri verir |
| [`Window.move_to(x, y)`](../../reference/navml/widgets/window/window.md#windowmove_to), [`resize_to(w, h)`](../../reference/navml/widgets/window/window.md#windowresize_to), [`locate(x, y, w, h)`](../../reference/navml/widgets/window/window.md#windowlocate) | yerleştirir; masaüstünün içinde ve en küçük boyutunun üstünde tutar |
| [`Window.toggle_zoom()`](../../reference/navml/widgets/window/window.md#windowtoggle_zoom) | masaüstünü doldurur ya da geri döner |
| [`Window.begin_move()`](../../reference/navml/widgets/window/window.md#windowbegin_move) | Ctrl+F5: oklar taşır, Shift+oklar boyutlandırır, Enter bırakır, Esc geri alır |
| [`Desktop.tile()`](../../reference/navml/widgets/desktop/desktop.md#desktoptile), [`cascade()`](../../reference/navml/widgets/desktop/desktop.md#desktopcascade), [`close_all()`](../../reference/navml/widgets/desktop/desktop.md#desktopclose_all) | *Pencere > Döşe*, *Kademeli*, *Tümünü kapat* |
| [`Window.request_close()`](../../reference/navml/widgets/window/window.md#windowrequest_close) | kullanıcının istediği gibi kapatır: pencere gerekiyorsa önce sorar |
| [`Window.close()`](../../reference/navml/widgets/window/window.md#windowclose) | hemen, soru sormadan kapatır |

`Desktop.open_windows`, pencerelerin reaktif bir demetidir (tuple); biri açıldığında ya da kapandığında yenisiyle
değiştirilir. Hepsini göstermek için ona bağlayın. *Pencere > Liste* (Alt+0), masaüstünün çalıştırdığı `WindowManager`
komutudur; her pencereyi, bir pencerenin geçersiz kılabileceği (override)
[`list_name()`](../../reference/navml/widgets/window/window.md#windowlist_name) ile listeler.

Masaüstünün kendi tuşları: Ctrl+F5 boyut/taşıma, Alt+Z büyütme, F9/Shift+F9 sonraki/önceki, Ctrl+F4 kapatma, Alt+0
liste.

## Kapatmadan önce sormak

Kaybedecek bir şeyi olan bir pencere bunu eşzamanlı olan
[`must_ask()`](../../reference/navml/widgets/window/window.md#windowmust_ask) içinde söyler ve bir iletişim kutusu
gösterebilen [`ask_to_close()`](../../reference/navml/widgets/window/window.md#windowask_to_close) içinde sorar.
Kapatma simgesi, Ctrl+F4, *Tümünü kapat* ve programdan çıkış, hepsi bunlardan geçer.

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

## İşaretlemede menü çubuğu

Menüler bir ağaç olarak yazılır. `SubMenu` bir kutu açar, `MenuItem` bir komut ister, `MenuLine` bir ayırıcıdır. Satır
içi biçim her öğeyi tek bir satırda tutar:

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

- Komutunu şu anda hiçbir şeyin çalıştıramadığı bir öğe gri görünür; `command` olmayan bir öğe her zaman gridir.
- `key` yalnızca hiçbir tuş tablosu komutu bağlamadığı sürece gösterilir; bağlı bir tuş, tuş atamasından okunur.
- `tooltip` açık menünün üzerinde görünür; `help_topic`, öğe vurgulanmışken F1'in gösterdiği şeydir.
- Bir öğenin yanındaki ✓ işareti komutun `checks()` sonucudur (bir `commands:` bloğundaki `checked:` satırı);
  `ticked: True` ne olursa olsun işaretler.
- Her alt menüye bir `id` verin: Python onu bununla bulur (`main_menu.window`).

## Bir pencerenin kendi menüsü

Bir pencerenin alt öğesi olan bir `SubMenu`, o pencere etkin olduğu sürece menü çubuğuna katılır; yeri
`after`/`before` (çubuktaki İngilizce bir başlık) ile belirlenir. `local_menu` aynı menüyü pencerenin sağ tıklama ve
Shift+F10 menüsü yapar:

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

Çubuk bu menüleri, [`context`](../../reference/navml/widgets/menu/menu_bar/menu_bar.md#menubarcontext) özelliği o
pencere olduğunda gösterir; Navigator bunu masaüstünün etkin penceresine bağlar.

## Python'dan menüler

`MenuBar` ve `SubMenu`, [`MenuContainer`](../../reference/navml/widgets/menu/sub_menu/sub_menu.md#menucontainer)'ın
metotlarını paylaşır. Bir çapa (`before=`, `after=`, `remove_entry`) bir öğe, onun tildesiz İngilizce başlığı ya da
bir komuttur.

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

## Açılır menüler

Bir [`PopupMenu`](../../reference/navml/widgets/menu/popup_menu/popup_menu.md#popupmenu) tek bir `SubMenu`'yü herhangi
bir yerde gösterir ve seçilen `MenuItem`'ı ya da `None` yanıtını verir. Bir iletişim kutusu gibi, `spawn` ile
başlatılır ve orada beklenir.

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

## Bağlam menüleri

Sağ tıklama, Menü tuşu ya da Shift+F10 bir widget'ın bağlam menüsünü açar. Bir pencere bunu `local_menu`'den alır.
Başka herhangi bir widget
[`ContextMenuHost`](../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenuhost)'u karıştırır
(mixin) ve hiçbir zaman çubuğa katılmayan bir
[`ContextMenu`](../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenu) alt öğesi tutar:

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

Seçilen komut, o sırada klavyeyi tutan öğeden değil, ana öğeden (host) çalışır. İşaretçinin altındakine bağlı bir menü
kurmak için
[`context_menu()`](../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenuhostcontext_menu)
metodunu geçersiz kılın.

## Komut paleti

Alt+Shift+P, Navigator'ın komut paletini açar: klavyenin bulunduğu yerden, komutu olan, etkin ya da gri her `MenuItem`
ve buna ek olarak bir tuş tablosunun orada bağladığı, başlığı olan her komut. Yeni bir komutun burada görünmesi için
ek bir şey gerekmez: `title` sahibi bir menü öğesi ya da tuş ataması yeterlidir.
