<!-- source: 6222934c4d1d -->
# リアクティブな値

リアクティブな属性は普通の属性のように見えますが、誰がそれを読んだかを覚えています。値を変えると、そこから派生したものはすべて古くなり、それを描画したウィジェットは再描画されます。そのすべては [`navkit.reactive`](../../reference/navkit/reactive.md) にあります。

| 宣言 | 内容 |
|---|---|
| [`reactive(default)`](../../reference/navkit/reactive.md#reactive) | ソース: 代入する値 |
| [`computed`](../../reference/navkit/reactive.md#computed) | 他の値から派生した値。それらが変わった後で読まれたときに再計算される |
| [`bind(expression)`](../../reference/navkit/reactive.md#bind) | *1 つのインスタンス*のリアクティブな属性で、式に追従するもの |
| [`effect(obj, function)`](../../reference/navkit/reactive.md#effect) | 入力が変わった後で再実行される副作用 |

## `reactive` と `computed`

<!-- test -->
```python
from navkit.reactive import computed, reactive


class Selection:
    names: tuple[str, ...] = reactive(())
    cursor: int = reactive(0)

    @computed
    def current(self) -> str | None:
        return self.names[self.cursor] if self.names else None


selection = Selection()
selection.names = ("a.txt", "b.txt")
selection.cursor = 1
assert selection.current == "b.txt"  # recomputed on read, once
```

`__dict__` を持つオブジェクトならどれでもこれらを持てます。[`Widget`](../../reference/navkit/widget.md#widget) では、どのリアクティブな属性が変わっても再描画が要求されます。変更可能な既定値は `factory=` で与えます: `entries: list = reactive(factory=list)`。

**書き込みは型注釈に照らしてチェックされます。** `count: int = reactive(0)` は `str` を [`ReactiveTypeError`](../../reference/navkit/reactive.md#reactivetypeerror) (`TypeError` の一種) で拒否します。チェックを省くには `Any` と注釈するか、注釈をまったく付けないでください。

## コレクションは置き換えなければならない

変更が検知されるのは、属性に*異なる*値が代入されたときです。リストをその場で変更して代入し直しても、何も変わりません。

```python
panel.entries.append(entry)               # nobody is told
panel.entries = panel.entries             # still nobody: the same object

panel.entries = [*panel.entries, entry]   # a new list: noticed
widget.classes = widget.classes | {"hot"} # frozensets the same way (or add_class())
```

## 算出値は書き込めない

算出値 (computed) は純粋です。描画の途中であっても、いつ再実行されるかわかりません。その中からリアクティブな属性に代入すると [`ReactiveError`](../../reference/navkit/reactive.md#reactiveerror) が送出されます。そうした処理にはエフェクトを使ってください。

```python
class Panel(Widget):
    @computed
    def total(self):
        self.status = "counting"  # ReactiveError: Panel.total is computed and may not assign Panel.status
        return sum(entry.size for entry in self.entries)
```

## バインディング

`obj.attr = bind(lambda obj: ...)` は、1 つのインスタンスの属性を式に追従させます。式はその属性を所有するオブジェクトを受け取ります。式は遅延して実行され、読んだものが変わったときだけ再実行されます。マークアップのプロパティ式はこれにコンパイルされます。

<!-- test -->
```python
from navkit.reactive import ReactiveError, bind, is_bound, reactive, unbind
from navkit.widget import Widget

parent = Widget(width=80, height=25)
child = parent.add(Widget())
child.width = bind(lambda w: w.parent.width // 2)
assert child.width == 40
parent.width = 100
assert child.width == 50

try:
    child.width = 10  # assigning over a live binding raises
except ReactiveError:
    pass

unbind(child, Widget.width)  # keeps the last value; now assignable again
child.width = 10
assert not is_bound(child, Widget.width)
```

- **ライブなバインディングの上に値を代入すると例外が送出されます。** 先に `unbind()` するか、別の `bind()` を代入して置き換えてください。
- [`unbind()`](../../reference/navkit/reactive.md#unbind)、[`is_bound()`](../../reference/navkit/reactive.md#is_bound)、[`peek()`](../../reference/navkit/reactive.md#peek) は、属性を文字列ではなくクラス属性 (`Widget.width`) で指定します。
- リアクティブでない属性への `bind()` は単に格納されるだけで、何も追従しません。その repr の `<unassigned binding ...>` でそれがわかります。
- ウィジェット自身がナビゲートするプロパティ (パネルの `path` など) はバインドできません。ユーザーの移動に合わせて代入されるからです。代わりに初期値を与えてください。

## エフェクト

エフェクトは作成時にすぐ 1 回実行され (それによって何を読むかを知ります)、その後はそれらの値のどれかが変わるたびに再び実行されます。エフェクトは**イベントのバッチの後、描画の前**に実行され、決してハンドラの途中では実行されません。代入をしても、スレッド経由でディスクを読んでも、その他何をしてもかまいません。

<!-- test -->
```python
from navkit.application import Application
from navkit.events import KeyEvent
from navkit.reactive import effect, reactive
from navkit.widget import Widget
from navigator.testing import FakeTerminal, run_app


class Viewer(Widget):
    path: str = reactive("")
    title: str = reactive("")

    def mounted(self):
        # In mounted(), not __init__: remove() disposes a widget's effects.
        effect(self, Viewer._retitle)

    def _retitle(self):
        self.title = f"View: {self.path or 'nothing'}"

    async def on_key(self, event):
        self.path = "/etc/hosts"
        return True


viewer = Viewer()
run_app(Application(viewer, terminal=FakeTerminal()), [KeyEvent("enter")])
assert viewer.title == "View: /etc/hosts"
```

取り除いて戻すことのあるウィジェットでは、**エフェクトは `mounted()` に置きます**。[`remove()`](../../reference/navkit/widget.md#widgetremove) はサブツリー全体のエフェクトを破棄し、戻されたウィジェットは再びマウントされます。`effect()` はハンドルを返し、その `dispose()` でもっと早く止めることができます。

エフェクトの中で、ある値に依存せずにそれを読むには [`peek(obj, Class.attr)`](../../reference/navkit/reactive.md#peek) を使います。典型的には、そのエフェクトがこれから代入する属性です。

## アプリケーションなしでのテスト

ループが動いていなければ、キューに入ったエフェクトをフラッシュするものはありません。モデルを直接変更するテストは、アサートする前に [`settle()`](../../reference/navigator/testing.md#settle) を呼びます。

<!-- test -->
```python
from navkit.reactive import effect, reactive
from navigator.testing import settle


class Model:
    query: str = reactive("")


model = Model()
searches = []
effect(model, lambda m: searches.append(m.query))
model.query = "*.py"
assert searches == [""]  # queued, not run
settle()
assert searches == ["", "*.py"]
```
