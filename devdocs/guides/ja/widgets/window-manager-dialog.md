<!-- source: 52603f794f43 -->
# WindowManagerDialog

窓 > 一覧 (Alt+0)、DOS Navigator の *ウィンドウ管理* です。[Desktop](desktop.md) のウィンドウを前面のものから順に [WindowList](window-list.md) に一覧します。OK はカーソル位置のウィンドウを答えとして返し、Close はそのウィンドウを閉じて、ウィンドウが残っている間はダイアログを開いたままにします。

![3 つのウィンドウを一覧している Windows Manager](../../en/widgets/shots/window-manager-dialog.svg)

デスクトップは `WindowManager` コマンド (Alt+0、Win+0) に対して自分でこれを開き、選ばれたウィンドウを前面に出します。そのため、アプリケーションに通常必要なのはキーだけです。

## マークアップで

表示内容や、ヘルプボタンが求めるヘルプページを変えるには、ドキュメントをこれから派生させます。手書きの半分では、リストは `windows`、ボタンは `pick`、`shut`、`abandon`、`helper` です。

```nml
from navml.widgets.window_manager import WindowManagerDialog

#: The Windows Manager, pointing F1 at the application's own page.
AppWindowManager(WindowManagerDialog):
    title: "Windows"
    help_topic: "windows.md"
```

## Python で

<!-- shot: 74x17 -->
```python
from navml.widgets import Desktop, Window
from navml.widgets.window_manager import WindowManagerDialog


def example() -> WindowManagerDialog:
    desktop = Desktop(width=80, height=23)
    for title in ("Notes", "Log", "Bookmarks"):
        desktop.open(Window(title=title, width=30, height=8))
    return WindowManagerDialog(desktop)
```

ほかのダイアログと同じく、ハンドラが開始するタスクから実行します。ハンドラの中で await してはいけません。

```python
from navml.widgets.window_manager import WindowManagerDialog


async def pick_window(app, desktop) -> None:
    chosen = await WindowManagerDialog(desktop).execute(app)
    if chosen is not None:
        desktop.activate(chosen)
```

## プロパティ

| 名前 | 説明 |
|---|---|
| `desktop` | ウィンドウを一覧するデスクトップ。コンストラクタの引数。 |
| `windows` | [WindowList](window-list.md)。 |
| `refresh()` | デスクトップの見えているウィンドウを、前面のものから順に一覧し直す。 |
| `accept()` | カーソル位置のウィンドウ。ダイアログの答え。 |
| `close_selected()` | カーソル位置のウィンドウを閉じる。必要なら先に確認する。 |

70 × 14 の [Dialog](dialog.md) で、矩形はすべてオリジナルのとおりです。カーソル位置のウィンドウが `closable` でない間は Close が灰色になり、最後のウィンドウが閉じるとダイアログも閉じます。

## キー

| キー | 動作 |
|---|---|
| Enter, Alt+K | カーソル位置のウィンドウを答えとして返す |
| Alt+L | そのウィンドウを閉じる |
| 1 .. 9 | その番号のウィンドウを答えとして返す |
| Esc | 取り消す |
| Alt+H | ヘルプ: アプリケーションの `Help` コマンド |

## 関連項目

- [ライブラリリファレンスの `WindowManagerDialog`](../../../reference/navml/widgets/window_manager/window_manager.md#windowmanagerdialog)
- [WindowList](window-list.md), [Window](window.md), [Desktop](desktop.md), [Dialog](dialog.md)
- [ウィンドウとメニュー](../10-windows-and-menus.md)
