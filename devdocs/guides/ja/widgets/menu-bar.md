<!-- source: ca34f140d756 -->
# MenuBar

画面の上端に並ぶメニューの行で、Turbo Vision の `TMenuBar` にあたります。F10 か Alt+文字でメニューを開きます。そのメニューは [SubMenu](#submenumenuitemmenuline) で、それぞれが項目、区切り線、さらにサブメニューを持ちます。

![File メニューを開いたメニューバー](../../en/widgets/shots/menu-bar.svg)

## マークアップで

メニューはツリーとして書きます。インライン形式では各項目を 1 行に収めます。

```nml
from navml.commands import CascadeWindows, CloseWindow, NextWindow, TileWindows, ZoomWindow
from navml.widgets.menu.menu_bar import MenuBar
from navml.widgets.menu.menu_item import MenuItem
from navml.widgets.menu.menu_line import MenuLine
from navml.widgets.menu.sub_menu import SubMenu

#: The application's menu.
MainMenu(MenuBar):
    SubMenu: text='~F~ile'
        id: file
        MenuItem: text='~O~pen...', key='F3'
        MenuItem: text='~S~ave', key='F2'
        MenuLine:
        MenuItem: text='E~x~it', key='Alt-X'
    SubMenu: text='~W~indow'
        id: window
        tooltip: "Arrange and switch windows"
        MenuItem: text='~Z~oom', command=ZoomWindow
        MenuItem: text='~N~ext', command=NextWindow
        MenuLine:
        MenuItem: text='~T~ile', command=TileWindows
        MenuItem: text='C~a~scade', command=CascadeWindows
        MenuLine:
        MenuItem: text='~C~lose', command=CloseWindow
```

サブメニューにはすべて `id` を付けます。Python からはそれで見つけます (`main_menu.window`)。File の項目はまだコマンドを指定していないので灰色で表示されます。下の Python の例のように、アプリケーションが処理するコマンドを各項目の `command=` に指定してください。

## Python で

`MenuBar` と `SubMenu` は、メニューを作り変更するための同じメソッドを共有しています。アンカー (`before=`、`after=`) は、項目、チルダを除いた英語のキャプション、またはコマンドです。

<!-- shot: 60x10 -->
```python
from navkit.commands import Command
from navml.commands import NextWindow, ZoomWindow
from navml.widgets.menu.menu_bar import MenuBar


class Open(Command):
    title = "Open"


class Save(Command):
    title = "Save"


class SaveAs(Command):
    title = "Save as"


class Exit(Command):
    title = "Exit"


def example() -> MenuBar:
    bar = MenuBar(width=60, height=1)
    file = bar.add_submenu("~F~ile")
    file.add_item("~O~pen...", Open, key="F3")
    file.add_item("~S~ave", Save, key="F2")
    file.add_line()
    file.add_item("E~x~it", Exit, key="Alt-X")
    file.add_item("Save ~a~s...", SaveAs, after="Save")
    window = bar.add_submenu("~W~indow")
    window.add_item("~Z~oom", ZoomWindow)
    window.add_item("~N~ext", NextWindow)
    return bar
```

項目は、アプリケーション内の何かがそのコマンドを実行できる間、有効です。それは `commands:` ブロック、またはフォーカスのあるウィジェットかその親の `on_<command>` ハンドラです。

項目はアプリケーションの実行中に変更できます。

```python
from navml.widgets.menu.menu_bar import MenuBar

bar = MenuBar()
file = bar.add_submenu("~F~ile")
file.add_item("~O~pen", key="F3")
file.add_item("~Q~uit")
file.entry("Open").disabled = True    # greyed whatever its command says
file.entry("Quit").hidden = True      # left out of the box
file.remove_entry("Open")
```

## SubMenu、MenuItem、MenuLine

| ウィジェット | 説明 | 書ける行 |
|---|---|---|
| `SubMenu` | メニューボックス。バーの上か、別のメニューの中にある | `text`、`id`、`tooltip`、`help_topic`。ウィンドウがバーに加えるときは `after`/`before` |
| `MenuItem` | コマンドを求める 1 つの項目 | `text`、`command`、`key`、`tooltip`、`help_topic`、`ticked` |
| `MenuLine` | 区切り線 | なし |

- 今そのコマンドを実行できるものがない項目は灰色になります。`command` のない項目は、メニューバーでは常に灰色です ([PopupMenu](popup-menu.md) では、代わりにその項目自体が答えになります)。
- `key` は、そのコマンドをどのキーテーブルも割り当てていない間だけ表示されます。割り当て済みのキーは、その割り当てから読み取られます。
- 項目の横の ✓ はコマンドの `checks()` によるものです。`ticked: True` はそれに関係なくチェックを付けます。

## キー

| キー | 動作 |
|---|---|
| F10 | 最初のメニューを開く |
| Alt+文字 | キャプションでその文字を示しているメニューを開く |
| Left, Right | 隣のメニュー |
| Up, Down, Home, End | 開いているメニューの中で移動する |
| Enter、文字 | 強調表示された項目、または文字が示す項目を実行する |
| Esc | メニューを閉じる |

## 関連項目

- [ライブラリリファレンスの `MenuBar`](../../../reference/navml/widgets/menu/menu_bar/menu_bar.md#menubar)
- [MenuBox](menu-box.md), [PopupMenu](popup-menu.md), [ContextMenu](context-menu.md)
- [ウィンドウとメニュー](../10-windows-and-menus.md)
