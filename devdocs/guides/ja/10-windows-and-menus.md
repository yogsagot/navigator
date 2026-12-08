<!-- source: 805c5d2b0d41 -->
# ウィンドウとメニュー

ウィンドウは [`Desktop`](../../reference/navml/widgets/desktop/desktop.md#desktop) の上に重なって置かれ、それぞれがユーザーが移動、サイズ変更、ズーム、クローズできる [`Window`](../../reference/navml/widgets/window/window.md#window) です。メニューは目に見えない項目ウィジェットのツリーで、[`MenuBar`](../../reference/navml/widgets/menu/menu_bar/menu_bar.md#menubar) または [`PopupMenu`](../../reference/navml/widgets/menu/popup_menu/popup_menu.md#popupmenu) が表示します。

## マークアップで書くウィンドウ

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

- **矩形は状態です。** ドラッグ、サイズ変更、ズームは `x`、`y`、`width`、`height` に代入するので、これらにはバインディングではなく `=` で初期値を与えてください。
- `first_focus` は、ウィンドウがアクティブになるたびにキーボードが移るコントロールを指定します。
- `zoomable`、`resizable`、`closable`、`tileable` (どれも既定でオン) は、枠の各部分をオフにします。
- `zoomed = True` にすると、デスクトップいっぱいに開きます。

## 開く、前面に出す、閉じる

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

| 呼び出し | 動作 |
|---|---|
| [`Desktop.open(window)`](../../reference/navml/widgets/desktop/desktop.md#desktopopen) | 最前面に追加し、番号を付け、キーボードを渡す |
| [`Desktop.activate(window)`](../../reference/navml/widgets/desktop/desktop.md#desktopactivate) | 前面に出し、キーボードを持っていたコントロールにキーボードを戻す |
| [`Window.move_to(x, y)`](../../reference/navml/widgets/window/window.md#windowmove_to)、[`resize_to(w, h)`](../../reference/navml/widgets/window/window.md#windowresize_to)、[`locate(x, y, w, h)`](../../reference/navml/widgets/window/window.md#windowlocate) | 配置する。デスクトップ内に、最小サイズ以上に保たれる |
| [`Window.toggle_zoom()`](../../reference/navml/widgets/window/window.md#windowtoggle_zoom) | デスクトップいっぱいにする、または元に戻す |
| [`Window.begin_move()`](../../reference/navml/widgets/window/window.md#windowbegin_move) | Ctrl+F5: 矢印で移動、Shift+矢印でサイズ変更、Enter で確定、Esc で元に戻す |
| [`Desktop.tile()`](../../reference/navml/widgets/desktop/desktop.md#desktoptile)、[`cascade()`](../../reference/navml/widgets/desktop/desktop.md#desktopcascade)、[`close_all()`](../../reference/navml/widgets/desktop/desktop.md#desktopclose_all) | *窓 > 並べて表示*、*重ねて表示*、*すべて閉じる* |
| [`Window.request_close()`](../../reference/navml/widgets/window/window.md#windowrequest_close) | ユーザーの求めに応じて閉じる。ウィンドウが確認を必要とすれば先に確認する |
| [`Window.close()`](../../reference/navml/widgets/window/window.md#windowclose) | 確認なしで今すぐ閉じる |

`Desktop.open_windows` はウィンドウのリアクティブなタプルで、ウィンドウが開いたり閉じたりするたびに置き換えられます。すべてのウィンドウを表示するにはこれにバインドします。*窓 > 一覧* (Alt+0) は `WindowManager` コマンドで、デスクトップが実行します。各ウィンドウは [`list_name()`](../../reference/navml/widgets/window/window.md#windowlist_name) で一覧に表示され、ウィンドウはこれをオーバーライドできます。

デスクトップ自身のキー: Ctrl+F5 でサイズ変更/移動、Alt+Z でズーム、F9/Shift+F9 で次/前、Ctrl+F4 で閉じる、Alt+0 で一覧。

## 閉じる前の確認

失うものがあるウィンドウは、同期メソッドの [`must_ask()`](../../reference/navml/widgets/window/window.md#windowmust_ask) でそれを知らせ、ダイアログを表示してよい [`ask_to_close()`](../../reference/navml/widgets/window/window.md#windowask_to_close) で確認します。閉じるアイコン、Ctrl+F4、*すべて閉じる*、終了のいずれもこれらを通ります。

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

## マークアップで書くメニューバー

メニューはツリーとして書きます。`SubMenu` はボックスを開き、`MenuItem` はコマンドを要求し、`MenuLine` は区切り線です。インライン形式では各項目を 1 行に収められます。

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

- そのコマンドを今実行できるものがない項目は灰色表示になります。`command` のない項目は常に灰色表示です。
- `key` は、どのキーテーブルもそのコマンドを割り当てていない間だけ表示されます。割り当てられたキーはその割り当てから読み取られます。
- `tooltip` は開いたメニューの上に表示され、`help_topic` は項目が強調表示されている間に F1 が表示するものです。
- 項目の横の ✓ はコマンドの `checks()` (`commands:` ブロックの `checked:` 行) です。`ticked: True` は条件にかかわらずチェックを付けます。
- すべてのサブメニューに `id` を付けてください。Python からはそれで見つけます (`main_menu.window`)。

## ウィンドウ自身のメニュー

ウィンドウの子である `SubMenu` は、そのウィンドウがアクティブな間メニューバーに加わり、`after`/`before` (メニューバーの英語のキャプション) で位置が決まります。`local_menu` は同じメニューを右クリックと Shift+F10 のメニューにします。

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

メニューバーは、[`context`](../../reference/navml/widgets/menu/menu_bar/menu_bar.md#menubarcontext) がそのウィンドウのときにこうしたメニューを表示します。Navigator はこれをデスクトップのアクティブなウィンドウにバインドしています。

## Python から扱うメニュー

`MenuBar` と `SubMenu` は [`MenuContainer`](../../reference/navml/widgets/menu/sub_menu/sub_menu.md#menucontainer) のメソッドを共有します。アンカー (`before=`、`after=`、`remove_entry`) には、項目そのもの、チルダを除いた英語のキャプション、またはコマンドを指定します。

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

## ポップアップメニュー

[`PopupMenu`](../../reference/navml/widgets/menu/popup_menu/popup_menu.md#popupmenu) は 1 つの `SubMenu` を任意の位置に表示し、選ばれた `MenuItem` か `None` を返します。ダイアログと同じく、`spawn` で開始し、その中で await します。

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

## コンテキストメニュー

右クリック、Menu キー、または Shift+F10 でウィジェットのコンテキストメニューが開きます。ウィンドウは `local_menu` からそれを得ます。それ以外のウィジェットは [`ContextMenuHost`](../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenuhost) をミックスインし、[`ContextMenu`](../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenu) の子を持ちます。これはメニューバーには決して加わりません。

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

選ばれたコマンドは、キーボードを持っていたものからではなく、ホストから実行されます。ポインタの下にあるものに応じて変わるメニューを作るには、[`context_menu()`](../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenuhostcontext_menu) をオーバーライドします。

## コマンドパレット

Alt+Shift+P で Navigator のコマンドパレットが開きます。キーボードがあった場所から見た、コマンドを持つすべての `MenuItem` (有効なものも灰色表示のものも) と、そこでキーテーブルが割り当てているタイトル付きのすべてのコマンドが並びます。新しいコマンドを表示させるのに追加の作業は要りません。`title` を持つメニュー項目かキー割り当てがあれば十分です。
