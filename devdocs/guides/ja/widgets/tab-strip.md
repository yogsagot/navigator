<!-- source: 2c764be8188a -->
# TabStrip

ドキュメントごとに 1 つのタブを並べた行で、各タブには閉じる印があります。エディタウィンドウがテキストの上に表示するものです。[TabView](tab-view.md) と違い、ページを持ちません。キャプションを保持し、マウスで求められたことをイベントとして伝えます。ドキュメントの切り替え、クローズ、並べ替えは、それが置かれたウィンドウが行います。

![3 つのタブが並ぶウィンドウ。2 番目は未保存の印が付いている](../../en/widgets/shots/tab-strip.svg)

## マークアップで

`items` は `TabItem` のタプルで、Python から設定します。マークアップはストリップを配置し、そのイベントを処理します。

```nml
from navml.widgets.tab_strip import TabStrip
from navml.widgets.window import Window

#: Several documents, a tab each.
DocumentsWindow(Window):
    title: "Documents"

    TabStrip:
        id: tabs
        x: 1
        y: 1
        height: 1
        anchors:
            right: 1
```

```python
# documents_window.py
from navml.widgets.tab_strip import TabClosing, TabItem, TabMoved, TabSelected
from navml.widgets.window import Window


class DocumentsWindow(Window):
    def show(self, names: list[str]) -> None:
        self.tabs.items = tuple(TabItem(name) for name in names)
        self.tabs.current = 0

    async def on_tabs_tab_selected(self, event: TabSelected) -> bool:
        self.tabs.current = event.index         # the strip only asks; the window decides
        return True

    async def on_tabs_tab_closing(self, event: TabClosing) -> bool:
        items = list(self.tabs.items)
        del items[event.index]
        self.tabs.items = tuple(items)          # a new tuple: a changed one would not count
        self.tabs.current = min(self.tabs.current, len(items) - 1)
        return True

    async def on_tabs_tab_moved(self, event: TabMoved) -> bool:
        items = list(self.tabs.items)
        items.insert(event.new, items.pop(event.old))
        self.tabs.items = tuple(items)
        self.tabs.current = event.new
        return True
```

## Python で

<!-- shot: 52x7 -->
```python
from navml.widgets.tab_strip import TabItem, TabStrip
from navml.widgets.window import Window


def example() -> Window:
    window = Window(x=1, y=0, width=50, height=6, title="Documents")
    strip = TabStrip(parent=window, x=1, y=1, width=48, height=1)
    strip.items = (
        TabItem("main.py"),
        TabItem("README.md", marked=True, tooltip="Not saved"),
        TabItem("setup.cfg"),
    )
    strip.current = 1
    return window
```

## プロパティ

| プロパティ | 既定値 | 説明 |
|---|---|---|
| `items` | `()` | 左から右へ並ぶタブ。`TabItem` で表す。変更するにはタプルを置き換える。 |
| `current` | `-1` | 現在のタブのインデックス。なければ `-1`。 |
| `first` | `0` | 表示される最初のタブ。幅に収まらないほど長い行のためのもの。 |

`TabItem` は `caption`、`marked` (未保存: 名前の前に `☼`)、`tooltip` からなります。

パーツ: `::tab` (現在のタブには `:selected`)、`::close`、`::mark`、`::arrow`。

| メソッド | 動作 |
|---|---|
| `reveal(index)` | タブ *index* が見えるようにスクロールする |
| `scroll(delta)` | 行をタブ *delta* 個分動かす |
| `tab_at(x)` | 列 *x* の下にあるタブ |

## イベント

| イベント | いつ | ハンドラ |
|---|---|---|
| `TabSelected(index)` | タブが押されたとき | `on_tab_selected` |
| `TabClosing(index)` | その `×` がクリックされたとき | `on_tab_closing` |
| `TabMoved(old, new)` | つかんだタブが隣のタブの半分を越えてドラッグされたとき | `on_tab_moved` |

右クリックで *閉じる*、*すべて閉じる*、*これ以外を閉じる* のメニューが開きます。これらはストリップから外側に向けてコマンド `CloseTab`、`CloseAllTabs`、`CloseOtherTabs` (`navml.widgets.tab_strip.commands`) を求め、ウィンドウがそれを処理します。ホイールと矢印は、幅に収まらないほど長い行をスクロールします。

## 関連項目

- [ライブラリリファレンスの `TabStrip`](../../../reference/navml/widgets/tab_strip/tab_strip.md#tabstrip)
- [TabView](tab-view.md), [WindowStrip](window-strip.md), [Window](window.md)
- [イベント、コマンド、キー](../05-events-commands-keys.md)
