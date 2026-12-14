<!-- source: cb0792a55b81 -->
# ContextMenu

ウィジェット自身のメニューで、ユーザーがそれを指した場所に開きます: 右クリック、Menu キー、または Shift+F10 です。これは独自の拡張で、DOS Navigator にも Turbo Vision にもありませんでした。2 つの部品からなります: `ContextMenu` は、それが属するウィジェットの子として宣言する [SubMenu](menu-bar.md#submenumenuitemmenuline) で、メニューバーには加わりません。`ContextMenuHost` はミックスインで、それを [PopupMenu](popup-menu.md) で開き、選ばれたコマンドをホストから実行します。

![ウィンドウ内のリストで、ある行の上にコンテキストメニューが開いている](../../en/widgets/shots/context-menu.svg)

## マークアップで

[Window](window.md) にはミックスインは不要です。その `local_menu` が開くメニューです。そこに `ContextMenu` の子を指定するか、メニューバーにも表示される `SubMenu` を指定すれば、2 つは同じ一覧になります:

```nml
from navml.commands import CloseWindow, NextWindow, ZoomWindow
from navml.widgets.menu.context_menu import ContextMenu
from navml.widgets.menu.menu_item import MenuItem
from navml.widgets.menu.menu_line import MenuLine
from navml.widgets.window import Window

#: A window whose right click offers its own commands.
NotesWindow(Window):
    title: "Notes"
    local_menu: notes_menu

    ContextMenu:
        id: notes_menu
        MenuItem: text='~Z~oom', command=ZoomWindow
        MenuItem: text='~N~ext', command=NextWindow
        MenuLine:
        MenuItem: text='~C~lose', command=CloseWindow
```

[InputLine](input-line.md) は独自の *切り取り*、*複写*、*貼り付け*、*消去*、*すべて選択* を持っています。

## Python で

その他のウィジェットは `ContextMenuHost` をミックスインし、`ContextMenu` の子を持ちます:

<!-- shot: 46x12 -->
```python
from navml.widgets import ContextMenu, ContextMenuHost, ListViewer, Window
from navml.widgets.dialog.commands import ClipboardCopy, SelectAll


class FileList(ContextMenuHost, ListViewer):
    def __init__(self, **kwargs) -> None:
        super().__init__(**kwargs)
        menu = ContextMenu(parent=self)
        menu.add_item("~C~opy", ClipboardCopy, "Ctrl-Ins")
        menu.add_line()
        menu.add_item("Select ~a~ll", SelectAll)

    def prepare_context(self, x: int, y: int) -> None:
        index = self.index_at(x, y)          # move to the row clicked first
        if index is not None:
            self.cursor = index


def example() -> Window:
    window = Window(title="Files", x=2, y=1, width=36, height=10)
    files = FileList(parent=window, framed=False)
    files.pin_edges(left=1, right=1, top=1, bottom=1)
    files.items = ["notes.txt", "report.pdf", "photo.jpg", "backup.tar"]
    window.first_focus = files
    return window
```

選ばれたコマンドは、キーボードを持っていたものからではなくホストから実行されるので、ホストの `on_*` ハンドラと `commands:` がそれに応答します。

## フック

ホストはこれらをオーバーライドできます。それぞれに既定の動作があります。

| メソッド | 既定値 | 説明 |
|---|---|---|
| `context_menu()` | 最初の表示中の `ContextMenu` の子 | 今表示するメニュー。なければ None。ポインタの下にあるものに応じたメニューを作るにはオーバーライドします。 |
| `prepare_context(x, y)` | 何もしない | ボックスが開く前に、ホスト自身のカーソルをクリック位置に移します。 |
| `context_point()` | キャレットの下、なければ `(1, 1)` | キーボードでボックスを開く位置。 |
| `context_focus` | `True` | メニューを開くとホストにキーボードが渡るかどうか。 |

右ボタンに別の意味を持たせるホストは、クリックに対して `context_menu()` から None を返します。

ほかのコードは `contribute(HostClass, add)` で、あるクラスのすべてのホストに項目を追加できます。`add(host, menu)` が項目を追加します。項目はボックスが閉じると再び取り除かれ、`withdraw()` で追加そのものを取り消します。

## キー

| キー | 動作 |
|---|---|
| 右クリック | ポインタの位置で準備し、そこにメニューを開きます |
| Menu, Shift+F10 | `ShowContextMenu` コマンド: `context_point()` の位置に開きます |

ボックスの中では、キーは [PopupMenu](popup-menu.md) のものと同じで、右ボタンでも選べます。

## 関連項目

- [ライブラリリファレンスの `ContextMenu`](../../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenu)、[`ContextMenuHost`](../../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenuhost)
- [PopupMenu](popup-menu.md)、[MenuBox](menu-box.md)、[Window](window.md)
- [ウィンドウとメニュー](../10-windows-and-menus.md)
