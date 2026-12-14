<!-- source: f217fd9d443a -->
# WindowStrip

[Desktop](desktop.md) のウィンドウを番号で 1 行に並べ、最前面のものに印を付けます。クリックするとそのウィンドウが前面に出て、ホイールで順に切り替わります。Navigator はこれをメニューバーの右端に置きます。ウィンドウが 2 つ未満のときは何も描画しません。1 つなら見えなくなることはないからです。

![3 つのウィンドウの上の、右端にウィンドウストリップがあるメニューバー](../../en/widgets/shots/window-strip.svg)

## マークアップで

```nml
from navml.widgets.desktop import Desktop
from navml.widgets.menu.menu_bar import MenuBar
from navml.widgets.window_strip import WindowStrip

#: A menu bar over a desktop, the windows listed at the bar's right end.
Screen:
    Desktop:
        id: desktop
        y: 1
        anchors:
            left: 0
            right: 0
            bottom: 0

    MenuBar:
        id: menu
        y: 0
        height: 1
        anchors:
            left: 0
            right: 0

    WindowStrip:
        desktop: desktop
        labels: True
        align: "right"
        y: 0
        height: 1
        anchors:
            left: 10
            right: 1
```

ストリップはバーの上に描画されるよう、バーの後に置きます。

## Python で

<!-- shot: 60x12 -->
```python
from navkit.widget import Widget
from navml.widgets import Desktop, Window
from navml.widgets.menu.menu_bar import MenuBar
from navml.widgets.window_strip import WindowStrip


def example() -> Widget:
    screen = Widget()
    desktop = Desktop(parent=screen)
    desktop.pin_rect(0, 1, 60, 11)
    for k, title in enumerate(("Notes", "Log", "Bookmarks")):
        desktop.open(Window(title=title, x=2 + 6 * k, y=1 + 2 * k, width=30, height=6))
    bar = MenuBar(parent=screen)
    bar.pin_rect(0, 0, 60, 1)
    bar.add_submenu("~F~ile")
    # Bound, not assigned: a plain parent lays an assigned rectangle out to its own size.
    strip = WindowStrip(parent=screen)
    strip.pin_rect(10, 0, 49, 1)
    strip.desktop = desktop
    strip.labels = True
    strip.align = "right"
    return screen
```

## プロパティ

| プロパティ | 既定値 | 説明 |
|---|---|---|
| `desktop` | `None` | ウィンドウを一覧表示するデスクトップ。 |
| `labels` | `False` | チップが番号の後にウィンドウの `short_name()` を表示するかどうか。 |
| `align` | `"left"` | チップを幅のどちらの端に寄せるか: `"left"` または `"right"`。 |

幅に収まらない名前は均等に削られ、番号だけになるまで短くなります。それでも収まらないものは末尾に `+3` のように数で示されます。チップのツールチップは、そのウィンドウの完全な名前と、そのウィンドウを前面に出すキーです。

スタイルシート用のパーツは `WindowStrip::chip` と `WindowStrip::number` で、それぞれ最前面のウィンドウには `:selected` が付きます。

## イベントとキー

キーは受け取りません。チップをクリックするとそのウィンドウがアクティブになります。ストリップ上でホイールを回すと次または前の番号のウィンドウが前面に出て、最後から最初に循環します。

## 関連項目

- [ライブラリリファレンスの `WindowStrip`](../../../reference/navml/widgets/window_strip/window_strip.md#windowstrip)
- [Desktop](desktop.md), [Window](window.md), [WindowList](window-list.md)
- [ウィンドウとメニュー](../10-windows-and-menus.md)
