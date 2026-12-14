<!-- source: ca7062c22550 -->
# MenuBox

開いている 1 つのメニューです。項目を枠で囲んだ列で、そのうち 1 つが選択されており、Turbo Vision の `TMenuBox.Draw` と同じように描画されます。[MenuBar](menu-bar.md) はキャプションの下に、[PopupMenu](popup-menu.md) は任意の場所にこれを開きます。`MenuBox` はそれらが描画するもので、自分ではキーを受け取りません。

!["Edit" というタイトルのメニューボックス。2 番目の項目が選択され、1 つが灰色になっている](../../en/widgets/shots/menu-box.svg)

アプリケーションが自分でボックスを作ることはまれで、[SubMenu](menu-bar.md#submenumenuitemmenuline) を書いて、バーかポップアップに開かせます。直接作るのは、プレビューのように、キーボードを受け取らないメニューを描画するときです。

## マークアップで

ボックスが表示するのは `SubMenu` の項目です。ボックス自体は、それを開く側が作ります。

```nml
from navml.widgets.dialog.commands import ClipboardCopy, ClipboardCut, ClipboardPaste
from navml.widgets.menu.menu_item import MenuItem
from navml.widgets.menu.menu_line import MenuLine
from navml.widgets.menu.sub_menu import SubMenu

#: The entries an Edit box shows.
EditMenu(SubMenu):
    text: "~E~dit"
    MenuItem: text='Cu~t~', command=ClipboardCut
    MenuItem: text='~C~opy', command=ClipboardCopy
    MenuItem: text='~P~aste', command=ClipboardPaste
```

## Python で

<!-- shot: 32x10 -->
```python
from navml.widgets.dialog.commands import ClipboardCopy, ClipboardCut, ClipboardPaste, SelectAll
from navml.widgets.menu.menu_box import MenuBox
from navml.widgets.menu.sub_menu import SubMenu


def example() -> MenuBox:
    menu = SubMenu(text="~E~dit")
    menu.add_item("Cu~t~", ClipboardCut, key="Shift-Del")
    menu.add_item("~C~opy", ClipboardCopy, key="Ctrl-Ins")
    menu.add_item("~P~aste", ClipboardPaste, key="Shift-Ins").disabled = True
    menu.add_line()
    menu.add_item("Select ~a~ll", SelectAll)
    box = MenuBox(menu, title="Edit")
    width, height = MenuBox.measure(menu, title="Edit")
    box.pin_rect(2, 1, width, height)    # a box keeps the size it is opened with
    box.current = 1
    return box
```

`MenuBox.measure(menu)` は、*menu* のためのボックスが取る `(width, height)` です。幅は最も広い項目に 6 と、そのキーと 2 つの空白を足したもので、10 を下回ることはありません。高さは項目 1 つにつき 1 行と、枠の 2 行です。それより短く開いたボックスはスクロールし、項目が隠れている側の枠に `▲` と `▼` が表示されます。

## プロパティ

| 名前 | 既定値 | 説明 |
|---|---|---|
| `menu` | `None` | 表示する `SubMenu`。コンストラクタの最初の引数。 |
| `current` | `-1` | 選択されている項目。`entries()` へのインデックスで、なしなら -1。 |
| `title` | `""` | 上の枠の中央に置くキャプション。ボックスはそれが収まるよう広がる。 |
| `footer` | `""` | 下の枠の中央に置くキャプション。 |
| `behind` | `None` | どの項目が有効かを、その視点から決めるウィジェット。 |
| `shadow` | `True` | Turbo Vision の影を落とす。 |

項目は、`disabled` であるか、`behind` からそのコマンドを実行できるものがないときに灰色になります。オンになっているトグルには `√` が付きます。スタイルシート向けのパーツは `MenuBox::item` と `MenuBox::hotkey` で、それぞれに `:selected` と `:disabled` があります。

## キー

ありません。それを開いたバーやポップアップが `current` を動かし、選択します。`step(delta)`、`move(delta)`、`page(delta)` は、それらが区切り線を飛ばしながら選択を動かすための手段です。

## 関連項目

- [ライブラリリファレンスの `MenuBox`](../../../reference/navml/widgets/menu/menu_box/menu_box.md#menubox)
- [MenuBar](menu-bar.md), [PopupMenu](popup-menu.md), [ContextMenu](context-menu.md)
- [ウィンドウとメニュー](../10-windows-and-menus.md)
