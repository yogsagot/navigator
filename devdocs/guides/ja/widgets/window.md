<!-- source: 7ab097e11283 -->
# Window

[Desktop](desktop.md) 上の枠付きウィンドウで、ユーザーはドラッグ、サイズ変更、ズーム、クローズができます。Turbo Vision の `TWindow` です。ウィンドウは重なり合い、いちばん上のものがアクティブでキーボードを持ちます。

!["Bookmarks" というタイトルの、リストを含むウィンドウ](../../en/widgets/shots/window.svg)

## マークアップで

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
    height = 12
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

矩形は状態です: ドラッグ、サイズ変更、ズームは `x`、`y`、`width`、`height` に代入するので、これらにはバインディングではなく `=` で初期値を与えます。

## Python で

<!-- shot: 50x12 -->
```python
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.window import Window


def example() -> Window:
    window = Window(title="Bookmarks", x=5, y=1, width=40, height=10, min_width=24)
    places = ListViewer(parent=window, framed=False)
    places.pin_edges(left=1, right=1, top=1, bottom=1)   # markup's `anchors: fill: 1`
    places.items = ["/home/user", "/etc", "/var/log", "/srv/backup", "/tmp"]
    window.first_focus = places
    return window
```

ウィンドウはデスクトップ上で開くことで表示されます。デスクトップはウィンドウに番号を付け、いちばん上に置き、キーボードを渡します:

```python
from navml.widgets import Desktop, Window

desktop = Desktop()
notes = desktop.open(Window(title="Notes", x=2, y=1, width=30, height=10))
notes.move_to(4, 2)       # kept on the desktop
notes.resize_to(36, 12)   # kept above min_width and min_height
notes.toggle_zoom()       # fill the desktop, or go back
notes.close()             # off the desktop; the next one is activated
```

## プロパティ

| プロパティ | 既定値 | 説明 |
|---|---|---|
| `title` | `""` | 上辺の中央に表示されます。 |
| `number` | `0` | Win+1 .. Win+9 とウィンドウストリップでの位置。デスクトップが与えます。 |
| `closable` | `True` | `[■]` アイコンが描かれ、それで閉じられるかどうか。 |
| `zoomable` | `True` | `[↑]` アイコンが描かれ、タイトルのダブルクリックでズームするかどうか。 |
| `resizable` | `True` | 右下の角がつまみになるかどうか。 |
| `tileable` | `True` | *窓 > 並べて表示* と *重ねて表示* で配置されるかどうか。 |
| `min_width`, `min_height` | `16`, `6` | サイズ変更で小さくできる最小値。 |
| `zoomed` | `False` | デスクトップ全体を占めているかどうか。`toggle_zoom()` で切り替え、決してバインドしません。 |
| `first_focus` | `None` | アクティブになるたびにキーボードが移るコントロール。 |
| `local_menu` | `None` | 右クリックまたは Shift+F10 でその上に開くメニュー。[ContextMenu](context-menu.md) を参照してください。 |
| `help_topic` | `""` | アクティブな間に F1 が表示するもの。 |

失うものがあるウィンドウは `must_ask()` から `True` を返し、`ask_to_close()` で確認します。閉じるアイコン、Ctrl+F4、*すべて閉じる*、終了はこれらを通ります。

## キー

デスクトップのキーはアクティブなウィンドウに作用します:

| キー | 動作 |
|---|---|
| Ctrl+F5 | サイズと位置: 矢印キーで移動、Shift+矢印キーでサイズ変更、Enter で確定、Esc で元に戻します |
| Alt+Z | ズーム、または元に戻します |
| F9, Shift+F9 | 次または前のウィンドウ |
| Ctrl+F4 | 閉じます |
| Alt+0 | ウィンドウの一覧 ([WindowManagerDialog](window-manager-dialog.md)) |
| Alt+Shift+F1 .. F9 | その番号のウィンドウ |

タイトルをドラッグすると移動し、つまみをドラッグするとサイズが変わり、`[■]` をクリックすると閉じます。

## 関連項目

- [ライブラリリファレンスの `Window`](../../../reference/navml/widgets/window/window.md#window)
- [Desktop](desktop.md)、[WindowStrip](window-strip.md)、[WindowManagerDialog](window-manager-dialog.md)
- [ウィンドウとメニュー](../10-windows-and-menus.md)
