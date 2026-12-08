<!-- source: 6222934c4d1d -->
# 反應式值

反應式屬性看起來像一般屬性，但它會記住是誰讀取了它。變更它之後，所有由它衍生的東西都會過時；繪製過它的控制項會重繪。這一切都在 [`navkit.reactive`](../../reference/navkit/reactive.md) 中。

| 宣告 | 是什麼 |
|---|---|
| [`reactive(default)`](../../reference/navkit/reactive.md#reactive) | 來源：由您指派的值 |
| [`computed`](../../reference/navkit/reactive.md#computed) | 由其他值衍生的值，在它們變更後被讀取時重新計算 |
| [`bind(expression)`](../../reference/navkit/reactive.md#bind) | *單一實例*的反應式屬性，跟隨一個運算式 |
| [`effect(obj, function)`](../../reference/navkit/reactive.md#effect) | 副作用（effect），在其輸入變更後重新執行 |

## `reactive` 與 `computed`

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

任何具有 `__dict__` 的物件都可以擁有它們；在 [`Widget`](../../reference/navkit/widget.md#widget) 上，任何反應式屬性的變更都會要求重繪。可變的預設值以 `factory=` 提供：`entries: list = reactive(factory=list)`。

**寫入時會依型別註記檢查。** `count: int = reactive(0)` 會以 [`ReactiveTypeError`](../../reference/navkit/reactive.md#reactivetypeerror)（一種 `TypeError`）拒絕 `str`。註記為 `Any` 或完全不註記，即可略過檢查。

## 集合必須被取代

只有當屬性被指派一個*不同*的值時，變更才會被察覺。就地修改串列再把它指派回去，什麼也不會改變。

```python
panel.entries.append(entry)               # nobody is told
panel.entries = panel.entries             # still nobody: the same object

panel.entries = [*panel.entries, entry]   # a new list: noticed
widget.classes = widget.classes | {"hot"} # frozensets the same way (or add_class())
```

## 計算值不可寫入

計算值（computed）是純粹的：它隨時可能被重新執行，甚至在繪製途中。從計算值中指派反應式屬性會引發 [`ReactiveError`](../../reference/navkit/reactive.md#reactiveerror)。這種事請用副作用來做。

```python
class Panel(Widget):
    @computed
    def total(self):
        self.status = "counting"  # ReactiveError: Panel.total is computed and may not assign Panel.status
        return sum(entry.size for entry in self.entries)
```

## 繫結

`obj.attr = bind(lambda obj: ...)` 讓一個實例的屬性跟隨一個運算式。運算式會收到擁有該屬性的物件；它延遲執行，且只有在它讀取過的東西變更時才重新執行。標記中的屬性運算式就是編譯成這個。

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

- **在作用中的繫結上指派值會引發例外。** 請先 `unbind()`，或指派另一個 `bind()` 來取代它。
- [`unbind()`](../../reference/navkit/reactive.md#unbind)、[`is_bound()`](../../reference/navkit/reactive.md#is_bound) 和 [`peek()`](../../reference/navkit/reactive.md#peek) 以類別屬性（`Widget.width`）指名屬性，而不是以字串。
- 對非反應式的屬性使用 `bind()`，只會單純儲存起來：不會跟隨任何東西。它的 repr `<unassigned binding ...>` 會透露這一點。
- 控制項自己會導覽的屬性，例如面板的 `path`，不能被繫結：它會隨使用者移動而被指派。請改為給它一個初始值。

## 副作用

副作用會立即執行一次（它藉此得知自己讀取了哪些值），之後只要其中任一值變更就再次執行。它在**事件批次之後、繪製之前**執行，絕不會在處理常式途中執行。它可以指派值、透過執行緒讀取磁碟，或做任何其他事。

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

對於任何可能被移除再放回的控制項，**副作用屬於 `mounted()`**：[`remove()`](../../reference/navkit/widget.md#widgetremove) 會釋放整個子樹的副作用，而放回的控制項會再次被掛載。`effect()` 會傳回一個控制代碼，呼叫其 `dispose()` 可提早停止它。

使用 [`peek(obj, Class.attr)`](../../reference/navkit/reactive.md#peek) 可以在副作用中讀取一個值而不依賴它，通常是副作用即將指派的那個屬性。

## 不透過應用程式進行測試

沒有迴圈在執行時，沒有東西會清空排入佇列的副作用。直接變更模型的測試要在斷言之前呼叫 [`settle()`](../../reference/navigator/testing.md#settle)。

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
