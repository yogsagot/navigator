<!-- source: 5d5c54aadec6 -->
# Python から扱うウィジェット

マークアップでできることはすべて Python でできます。マークアップは Python を生成するだけだからです。このページでは、コードでウィジェットを作成、変更、バインド、検索、フォーカス、削除し、最後につまずきやすい規則を挙げます。

## 作成

すべての [`Widget`](../../reference/navkit/widget.md#widget) は、ジオメトリと `parent` をキーワード引数で受け取ります。コンポーネントは、宣言している各プロパティも受け取ります。

```python
from navkit.widget import Widget
from navml.widgets import Button, Dialog, Field, Label

root = Widget(width=80, height=24)
panel = Widget(parent=root, x=0, y=1, width=40, height=20)   # added to root
dialog = Dialog(title="Connect", buttons="ok-cancel", modal_width=50, modal_height=9)
host = Field(parent=dialog, x=2, y=2, width=46, label_text="~H~ost", label_width=8)
ok = Button("~G~o", parent=dialog, x=2, y=5, width=11, height=2, default=True)
```

コンポーネントのマークアップが作る子は、コンストラクタの後にはすべて揃っています: `dialog.ok`、`dialog.cancel`、`host.entry`。

## 追加と配置

`parent.add(child)` (またはコンストラクタの `parent=`) でウィジェットを取り付けます。すでに画面上にあるウィジェットに追加すると、直ちにレイアウトされマウントされます。

素の `Widget` の親は、辺が**バインド**されていない限り、子を自身の大きさに合わせてレイアウトします。子を自分で配置するには、バインドします。

```python
from navkit.widget import Widget

root = Widget(width=80, height=24)
status = Widget(parent=root)
status.pin_rect(0, 23, 80, 1)                 # this rectangle, kept
backdrop = Widget(parent=root)
backdrop.fill_parent()                        # the parent's whole area, following it
sidebar = Widget(parent=root)
sidebar.pin_edges(left=0, top=1, bottom=1)    # insets, as markup's anchors:
sidebar.width = 20
```

マークアップコンポーネント (`Dialog`、`Window`) の子は、与えられたものをそのまま保ちます。コンポーネントは決して子をレイアウトしません。

## 独自のウィジェットをヘッドレスで実行する

<!-- test -->
```python
from navkit.application import Application
from navkit.events import KeyEvent
from navkit.reactive import reactive
from navkit.screen import Surface
from navkit.widget import Widget
from navigator.testing import FakeTerminal, run_app


class Counter(Widget):
    count: int = reactive(0)

    def __init__(self, **kwargs) -> None:
        super().__init__(**kwargs)
        self.can_focus = True

    def render(self, surface: Surface) -> None:
        surface.draw_text(0, 0, f"Count: {self.count}", self.style, self.width)

    async def on_key(self, event: KeyEvent) -> bool:
        if event.key == "+":
            self.count += 1          # a reactive write: the widget repaints
            return True
        return False                 # not ours: let it go on


root = Widget()
counter = Counter(parent=root)
counter.pin_rect(2, 1, 20, 1)
terminal = FakeTerminal(40, 5)
app = Application(root, terminal=terminal)

run_app(app, [
    lambda app: counter.focus(),
    KeyEvent(key="+", char="+"),
    KeyEvent(key="+", char="+"),
])
assert counter.count == 2
assert "Count: 0" in terminal.frames[0]
```

- `on_*` ハンドラはすべて `async def` です。同期のハンドラはクラスの作成時に拒否されます。
- ハンドラはイベントを消費したときに True を返します。
- リアクティブな属性は、どこで書き込んでも、それを読んだものすべてを再描画します。

## プロパティの変更

リアクティブな属性に代入すると、それを読むものすべてが追従します。拒否されること、または見落とされることが 2 つあります。

- **生きているバインディングへの代入は例外を送出します。** 先に `unbind()` してください。
- **コレクションは変更したと見なされるために、変更 (mutate) ではなく置き換える必要があります。** `w.items.append("new")` ではなく `w.items = [*w.items, "new"]` とします。

<!-- test -->
```python
from navkit.reactive import ReactiveError, bind, is_bound, unbind
from navkit.widget import Widget

root = Widget(width=80, height=24)
side = Widget(parent=root)
side.width = bind(lambda w: w.parent.width // 2)     # what markup's `width: parent.width // 2` is
assert side.width == 40
root.width = 100
assert side.width == 50

try:
    side.width = 10
except ReactiveError:
    pass                                             # bound: refused
else:
    raise AssertionError("assigning over a binding should raise")

unbind(side, Widget.width)                           # keep 50, follow nothing
side.width = 10
assert side.width == 10 and not is_bound(side, Widget.width)
```

`unbind()` は属性を文字列ではなく、その宣言 (`Widget.width`、`Label.text`) で指定します。

**譲る (yielding)** バインディングは、通常の代入で拒否されずに置き換えられる既定値です。マークアップの翻訳されたキャプションはこの方法でバインドされているので、`text: "O~K~"` に対して `dialog.ok.text = "~S~ave"` が使えます。

```python
from navkit.i18n import tr
from navkit.reactive import bind
from navml.widgets import Label

caption = Label()
caption.text = bind(lambda _o: tr("~N~ame"), yielding=True)   # follows the language
caption.text = "~T~itle"                                    # allowed: replaces it
```

ウィジェットの見た目は `inline_style` または `merge_style()` で記述します。`style` は算出値であり、代入できません。

## エフェクトは `mounted()` に置く

[`effect`](../../reference/navkit/reactive.md#effect) は関数を今実行し、読んだものが変わるたびに再び実行します。ウィジェットを取り除くとそのエフェクトは破棄されるので、取り除いて元に戻せるウィジェット (すべてのダイアログ、すべてのウィンドウ) は、取り付けるたびに実行される [`mounted()`](../../reference/navkit/widget.md#widgetmounted) でエフェクトを宣言します。リアクティブなグラフの外にあるもの (タイマー、プロセス) は [`unmounting()`](../../reference/navkit/widget.md#widgetunmounting) で解放します。

<!-- test -->
```python
from navkit.application import Application
from navkit.reactive import effect, reactive
from navkit.widget import Widget
from navigator.testing import FakeTerminal, settle


class Watcher(Widget):
    ticks: int = reactive(0)

    def mounted(self) -> None:
        super().mounted()
        self.seen = []
        effect(self, lambda w: w.seen.append(w.ticks))


root = Widget()
app = Application(root, terminal=FakeTerminal(40, 5))
watcher = Watcher(parent=root)        # mounted: the effect runs once
watcher.ticks = 1
settle()                              # what the loop does between events
assert watcher.seen == [0, 1]

root.remove(watcher)                  # its effects are disposed
watcher.ticks = 2
settle()
assert watcher.seen == [0, 1] and not watcher.is_mounted
```

実行中のループの外では、変更とエフェクトの結果の読み取りの間に `navigator.testing` の `settle()` を呼んでください。

## ウィジェットの検索

クエリ言語はありません。ツリーは単なる属性です。

```python
def find_all(widget, kind):
    """Every widget of class *kind* under *widget*."""
    for child in widget.children:
        if isinstance(child, kind):
            yield child
        yield from find_all(child, kind)
```

| 到達したいもの | 使うもの |
|---|---|
| マークアップの子 | 属性としての `id`: `dialog.ok`、`field.entry` |
| ツリー | `widget.children`、`widget.parent` |
| アプリケーション | `widget.application` (取り付けられるまでは None) |
| キーボードを持っているもの | `app.focused` |
| 最前面のダイアログまたはメニュー | `app.modal` |
| ウィンドウ | `desktop.windows()`、`desktop.active_window` |
| ダイアログのコントロール | `dialog.controls()` |

`Widget.name` はスタイルシートの `#name` セレクタが一致させるものであり、id ではありません。

## フォーカス

[`focus()`](../../reference/navkit/widget.md#widgetfocus) はウィジェットにキーボードを渡し、渡せたかどうかを返します。ウィジェットは `can_focus` を持ち、表示されていて、無効でなく、取り付けられていて、最前面にダイアログがあればその中になければなりません。`app.focus_next()` と `app.focus_next(reverse=True)` が Tab と Shift+Tab です。

**フォーカスは、表示内容を変えるのと同じ呼び出しの中で移します。** エフェクトから移してはいけません。エフェクトはイベントのバッチ全体の後でしか実行されないからです。

```python
from navkit.widget import Widget


class Pages(Widget):
    def show_page(self, page: Widget, first: Widget) -> None:
        for child in self.children:
            child.visible = child is page
        first.focus()            # here, in this call
```

ダイアログやウィンドウは、最初にキーボードを受け取るコントロールを `first_focus` で、マークアップまたはキーワード引数で指定します。

## 削除

`parent.remove(child)` は子とその下のすべてをアンマウントし、それらの `unmounting()` を実行し、エフェクトを破棄し、フォーカスがその中にあればフォーカスを外します。ウィジェットは後で再び追加できます。

```python
from navkit.widget import Widget

root = Widget(width=80, height=24)
note = Widget(parent=root)
root.remove(note)
assert note.parent is None
root.add(note)                    # back again; mounted() runs again
```

## ウィンドウとダイアログを閉じる

```python
async def finish(dialog, window) -> None:
    dialog.close("done")          # execute() answers "done"
    dialog.close()                # ... or None, a cancel
    window.request_close()        # as the close icon: asks first if must_ask()
    window.close()                # at once
```

ダイアログやウィンドウを手で親から取り除いてはいけません。`close()` は、それを await しているものにも応答し、次のウィンドウをアクティブにします。

## ハンドラからダイアログを開始する

ダイアログを await するハンドラはプログラムを固まらせます。ダイアログを描画しキーを届けるはずのループを占有しているからです。作業を `spawn` で開始して戻ってください。

```python
from navkit.events import KeyEvent
from navkit.widget import Widget
from navml.widgets import Dialog


class Panel(Widget):
    async def on_key(self, event: KeyEvent) -> bool:
        if event.key == "f8":
            self.spawn(self.erase())    # started; the handler returns at once
            return True
        return False

    async def erase(self) -> None:
        answer = await Dialog(title="Erase", prompt="Erase it?", buttons="yes-no").execute(self.application)
        if answer is True:
            ...
```

`spawn` には実行中のアプリケーションが必要です。アプリケーションに取り付けられていないウィジェットでは例外を送出します。
