<!-- source: 1c0cf3dcafd1 -->
# Desktop

ウィンドウが置かれる層で、背景を除いた Turbo Vision の `TDeskTop` にあたります。ウィンドウの順序を保持し (最前面のウィンドウがキーボードを持ちます)、ウィンドウに 1 から 9 の番号を付け、ズーム、次へ、閉じる、並べて表示、重ねて表示、一覧といったウィンドウのコマンドを実行します。デスクトップ自体は何も描画しないので、その背後にあるものがウィンドウの間に見えます。この図では DOS Navigator のデスクトップの模様です。

![デスクトップ上で重なった 2 つのウィンドウ。2 つ目が最前面でアクティブ](../../en/widgets/shots/desktop.svg)

## マークアップで

デスクトップの子として宣言したウィンドウは最初からデスクトップ上にあり、順番に番号が付きます。最後のものが最前面です。ウィンドウの矩形はユーザーが変更する状態なので、バインドせず、必ず `=` で与えます。

```nml
from navml.widgets.desktop import Desktop
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.window import Window

#: Two windows to start with.
Workspace(Desktop):
    Window:
        id: folders
        title: "Folders"
        x = 2
        y = 1
        width = 26
        height = 9

        ListViewer:
            items: ["bin", "docs", "src", "tests"]
            framed: False
            anchors:
                fill: 1

    Window:
        id: notes
        title: "Notes"
        x = 18
        y = 4
        width = 34
        height = 10

        ListViewer:
            items: ["Release on Friday", "Answer the mail", "Back up /srv"]
            framed: False
            anchors:
                fill: 1
```

デスクトップはウィンドウを置いてよい場所に配置します。通常はメニューバーとキーバーの間の帯を埋めます。サイズはデスクトップを配置する側がバインドし、デスクトップが縮むと、すべてのウィンドウがその上に引き戻されます。

## Python で

`open()` はウィンドウを最前面に追加し、番号を付け、キーボードを与えます:

<!-- shot: 56x16 -->
```python
from navml.widgets.desktop import Desktop
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.window import Window


def example() -> Desktop:
    desktop = Desktop(width=56, height=16)
    for title, x, y, items in (("Folders", 2, 1, ["bin", "docs", "src", "tests"]),
                               ("Notes", 18, 4, ["Release on Friday", "Answer the mail", "Back up /srv"])):
        window = Window(title=title, x=x, y=y, width=34 if title == "Notes" else 26, height=10)
        lines = ListViewer(parent=window, items=items, framed=False)
        lines.pin_edges(left=1, top=1, right=1, bottom=1)
        desktop.open(window)
    return desktop
```

その後、アプリケーションの実行中に:

```python
from navml.widgets.desktop import Desktop
from navml.widgets.window import Window

desktop = Desktop()
notes = desktop.open(Window(title="Notes", x=2, y=1, width=30, height=10))
log = desktop.open(Window(title="Log", x=10, y=4, width=30, height=10))
desktop.active_window          # log: the last opened is on top
desktop.activate(notes)        # bring it forward, with the control that had its keyboard
desktop.window_numbered(1)     # notes: Win+1, or Alt+Shift+F1
desktop.tile()                 # Window > Tile; also cascade() and close_all()
```

## プロパティとメソッド

| 名前 | 説明 |
|---|---|
| `active_window` | キーボードを持つ最前面のウィンドウ。空のデスクトップでは `None`。リアクティブです。 |
| `open_windows` | 開かれた順のウィンドウ。ウィンドウが開いたり閉じたりするたびに置き換えられるタプルです。リアクティブなので、一覧を表示するにはこれにバインドします。 |
| `open(window)` | ウィンドウを最前面に置き、番号を付け、キーボードを与えます。 |
| `activate(window)` | ウィンドウを前面に出し、最後にキーボードを持っていたコントロールにキーボードを戻します。 |
| `close_window(window)` | ウィンドウを取り除きます。次のウィンドウがアクティブになり、番号が詰められます。 |
| `windows()` | 最背面から最前面の順のウィンドウ。 |
| `window_numbered(n)` | 番号 *n* のウィンドウ (あれば)。 |
| `next_window()`, `previous_window()` | 次または前のウィンドウをアクティブにします。 |
| `tile()`, `cascade()`, `close_all()` | DOS Navigator の 窓 > 並べて表示、重ねて表示、すべて閉じる。 |

## イベントとキー

| イベント | いつ |
|---|---|
| `OpenedEvent` | アプリケーションの実行中にウィンドウが開かれた。 |
| `EmptiedEvent` | 最後のウィンドウが閉じられた。 |

| キー | 動作 |
|---|---|
| Ctrl+F5 | アクティブなウィンドウのサイズを変更、または移動します |
| Alt+Z | アクティブなウィンドウをズームします |
| F9, Shift+F9 | 次または前のウィンドウ |
| Ctrl+F4 | アクティブなウィンドウを閉じます |
| Alt+0, Win+0 | ウィンドウの一覧 |
| Win+1 .. Win+9, Alt+Shift+F1 .. F9 | その番号のウィンドウ |

キーはアクティブなウィンドウ自身の子の後にデスクトップに届くので、ウィンドウはキーを自分で処理できます。

## 関連項目

- [ライブラリリファレンスの `Desktop`](../../../reference/navml/widgets/desktop/desktop.md#desktop)
- [Window](window.md), [WindowList](window-list.md), [WindowStrip](window-strip.md), [WindowManagerDialog](window-manager-dialog.md)
- [ウィンドウとメニュー](../10-windows-and-menus.md)
