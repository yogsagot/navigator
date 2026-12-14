<!-- source: 4d80a046ef86 -->
# WindowList

行がウィンドウであるリストです。DOS Navigator の `TWindowList` で、[ウィンドウ管理](window-manager-dialog.md)の中にあるリストです。各行はウィンドウの番号とその `list_name()` です。カーソルは操作対象のウィンドウの上にあるので、並行するリストを同期させておく必要はありません。

![ダイアログ内の 3 つのウィンドウのリスト。それぞれに番号が付いています](../../en/widgets/shots/window-list.svg)

## マークアップで

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.window_list import WindowList

#: Pick one of the open windows.
PickWindowDialog(Dialog):
    modal_width: 40
    modal_height: 12
    title: "Go to window"

    WindowList:
        id: windows
        x: 2
        y: 2
        height: 5
        anchors:
            right: 2
        on_chosen: root.close(event.node)
```

リストは Python から埋めます: `dialog.windows.show(desktop.windows())`。

## Python で

<!-- shot: 46x14 -->
```python
from navml.widgets import Desktop, Window
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.window_list import WindowList


def example() -> Dialog:
    desktop = Desktop(width=80, height=23)
    for title in ("Notes", "Log", "Bookmarks"):
        desktop.open(Window(title=title, width=30, height=8))
    dialog = Dialog(title="Go to window", modal_width=40, modal_height=12)
    windows = WindowList(parent=dialog, x=2, y=2, width=36, height=5)
    windows.show(list(reversed(desktop.windows())))   # top first
    return dialog
```

`show(windows)` はウィンドウを一覧し、新しいウィンドウごとに一度だけ `list_name()` を問い合わせます。名前が空のウィンドウは除外されます。`selected` はカーソル位置のウィンドウです。

## プロパティ

`WindowList` は [ListViewer](list-viewer.md) で、その `items` はウィンドウです。

| プロパティ | 既定値 | 説明 |
|---|---|---|
| `items` | `[]` | 一覧するウィンドウ。`show()` で設定します。 |
| `cursor` | `0` | カーソルのある行。 |
| `selected` | | カーソル位置のウィンドウ、または None。 |

## イベントとキー

| キー | 動作 |
|---|---|
| Up, Down, PgUp, PgDn, Home, End | カーソルを移動します |
| Enter、ダブルクリック | `ChosenEvent` を発行します。その `node` はウィンドウです |
| 1 .. 9 | その番号のウィンドウを直ちに選びます |

## 関連項目

- [ライブラリリファレンスの `WindowList`](../../../reference/navml/widgets/window_list/window_list.md#windowlist)
- [WindowManagerDialog](window-manager-dialog.md)、[ListViewer](list-viewer.md)、[Window](window.md)
- [ウィンドウとメニュー](../10-windows-and-menus.md)
