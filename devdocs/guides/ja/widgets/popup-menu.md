<!-- source: 2dc25dfcc489 -->
# PopupMenu

単独で任意の場所に開き、選ばれた項目を答えとして返すメニューボックスです。Turbo Vision の `TMenuPopup` にあたり、DOS Navigator がパネルの上にドライブ文字を出すのに使っていたものです。ダイアログと同じように実行され、`execute()` は選ばれた `MenuItem` を、Esc なら None を返します。

!["Go to" というタイトルのポップアップ。その横に Recent サブメニューが開いている](../../en/widgets/shots/popup-menu.svg)

項目にコマンドは不要です。ポップアップは項目を返し、呼び出し側がそれに応じて動作します。コマンドを指定した項目は、それを実行できるものがない間は灰色になります。

## マークアップで

項目は `SubMenu` で、ほかのメニューと同じように宣言します。ポップアップは Python から作って実行します。

```nml
from navml.widgets.menu.menu_item import MenuItem
from navml.widgets.menu.menu_line import MenuLine
from navml.widgets.menu.sub_menu import SubMenu

#: Where Go to can take a panel.
GoToMenu(SubMenu):
    text: "Go to"
    footer: "Ins add"
    MenuItem: text='~1~ /home/user'
    MenuItem: text='~2~ /etc'
    MenuItem: text='~3~ /var/log'
    MenuLine:
    SubMenu: text='~R~ecent'
        id: recent
        MenuItem: text='/srv/backup'
        MenuItem: text='/tmp'
```

## Python で

<!-- shot: 50x12 -->
```python
from navml.widgets.menu.popup_menu import PopupMenu
from navml.widgets.menu.sub_menu import SubMenu


def example() -> PopupMenu:
    menu = SubMenu()
    for key, path in enumerate(("/home/user", "/etc", "/var/log"), 1):
        menu.add_item(f"~{key}~ {path}")
    menu.add_line()
    recent = menu.add_submenu("~R~ecent")
    recent.add_item("/srv/backup")
    recent.add_item("/tmp")
    # The box's corner at 4, 1; Recent (entry 4) opened, its first entry selected.
    return PopupMenu(menu, 4, 1, title="Go to", submenu=(4, 0))
```

ハンドラが開始するタスクから実行し (ハンドラの中で await してはいけません)、答えを読みます。

```python
from navml.widgets.menu.popup_menu import PopupMenu


async def go_to(app, menu, panel) -> None:
    popup = PopupMenu(menu, 4, 1, title="Go to", keys=("insert",))
    chosen = await popup.execute(app)
    if popup.pressed == "insert":
        ...                                    # Ins closed it on popup.selected
    elif chosen is not None:
        panel.path = chosen.text.split(" ", 1)[-1]
```

## プロパティ

すべてコンストラクタの引数です: `PopupMenu(menu, x, y, *, ...)`。

| 引数 | 既定値 | 説明 |
|---|---|---|
| `menu` | 空の `SubMenu` | 項目。 |
| `x`, `y` | `0`, `0` | 画面上のボックスの左上隅。収まらないときは画面内に戻される。 |
| `current` | `-1` | 開いたときに選択される項目。-1 なら選択できる最初の項目。 |
| `title`, `footer` | `""` | ボックスの上と下の枠のキャプション。 |
| `behind` | `None` | 項目のコマンドが有効かどうかを、その視点から決めるウィジェット。 |
| `keys` | `()` | 選択中の項目でボックスを閉じるキー。どのキーかは `pressed`、どの項目でかは `selected` が示す。 |
| `buttons` | `("left",)` | 選択に使うマウスボタン。コンテキストメニューは `"right"` を加える。 |
| `submenu` | `None` | `(index, current)`: 最初のボックスのうちすぐに開くサブメニューと、その中で選択する項目。 |
| `hints` | `()` | 開いている間にキーバーに表示する内容。`(label, caption)` の組。 |
| `help_topic` | `""` | 選択中の項目がトピックを指定していないときに F1 が表示するもの。 |

閉じた後、`selected` は選択されていた項目のインデックス、`pressed` は閉じるのに使われた `keys` のキー、または None です。画面より高いボックスは画面の高さに切り詰められ、スクロールします。

## キー

| キー | 動作 |
|---|---|
| Up, Down, Home, End | 区切り線を飛ばし、端で折り返して移動する |
| PgUp, PgDn | ボックスがスクロールするとき、ボックスの高さ分 |
| Enter、示された文字 | 選択する。サブメニューはその項目の横に開く |
| Right, Left | 選択中のサブメニューを開く。一番上のボックスを閉じる |
| Esc | 一番上のボックスを閉じる。最後のボックスでは None を返す |
| F1 | ヘルプ: 選択中の項目の `help_topic` |

クリックは、ボタンを離した位置のものを選択します。どのボックスの外側でボタンを押しても、ポップアップは閉じます。

## 関連項目

- [ライブラリリファレンスの `PopupMenu`](../../../reference/navml/widgets/menu/popup_menu/popup_menu.md#popupmenu)
- [MenuBox](menu-box.md), [ContextMenu](context-menu.md), [MenuBar](menu-bar.md)
- [ウィンドウとメニュー](../10-windows-and-menus.md)
