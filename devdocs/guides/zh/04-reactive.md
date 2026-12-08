<!-- source: 6222934c4d1d -->
# 响应式值

响应式属性看起来像普通属性，但它会记住谁读取过它。修改它，从它派生出的一切就都过时了；绘制过它的控件会重绘。这一切都在 [`navkit.reactive`](../../reference/navkit/reactive.md) 中。

| 声明 | 是什么 |
|---|---|
| [`reactive(default)`](../../reference/navkit/reactive.md#reactive) | 源：一个由你赋值的值 |
| [`computed`](../../reference/navkit/reactive.md#computed) | 从其他值派生出的值，在它们变化后被读取时重新计算 |
| [`bind(expression)`](../../reference/navkit/reactive.md#bind) | *单个实例*的响应式属性，跟随一个表达式 |
| [`effect(obj, function)`](../../reference/navkit/reactive.md#effect) | 副作用，在其输入变化后重新运行 |

## `reactive` 和 `computed`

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

任何带 `__dict__` 的对象都可以拥有它们；在 [`Widget`](../../reference/navkit/widget.md#widget) 上，任何响应式属性的变化都会请求重绘。可变的默认值用 `factory=` 给出：`entries: list = reactive(factory=list)`。

**写入会按类型注解检查。** `count: int = reactive(0)` 会以 [`ReactiveTypeError`](../../reference/navkit/reactive.md#reactivetypeerror)（一种 `TypeError`）拒绝 `str`。注解为 `Any` 或完全不加注解，即可跳过检查。

## 集合必须替换

只有当属性被赋予一个*不同的*值时，变化才会被察觉。就地修改一个列表再把它赋回去，什么也不会改变。

```python
panel.entries.append(entry)               # nobody is told
panel.entries = panel.entries             # still nobody: the same object

panel.entries = [*panel.entries, entry]   # a new list: noticed
widget.classes = widget.classes | {"hot"} # frozensets the same way (or add_class())
```

## 计算值不可写入

计算值（computed）是纯的：它可能在任何时刻被重新运行，甚至在绘制的过程中。在计算值中给响应式属性赋值会抛出 [`ReactiveError`](../../reference/navkit/reactive.md#reactiveerror)。这种事要用副作用来做。

```python
class Panel(Widget):
    @computed
    def total(self):
        self.status = "counting"  # ReactiveError: Panel.total is computed and may not assign Panel.status
        return sum(entry.size for entry in self.entries)
```

## 绑定

`obj.attr = bind(lambda obj: ...)` 让一个实例的属性跟随一个表达式。表达式接收拥有该属性的对象；它惰性运行，并且只在它读取过的某个值变化后才重新运行。标记中的属性表达式就编译成这个。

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

- **在活动的绑定上赋值会抛出异常。** 先 `unbind()`，或者赋予另一个 `bind()` 来替换它。
- [`unbind()`](../../reference/navkit/reactive.md#unbind)、[`is_bound()`](../../reference/navkit/reactive.md#is_bound) 和 [`peek()`](../../reference/navkit/reactive.md#peek) 通过类属性（`Widget.width`）而不是字符串来指定属性。
- 对非响应式属性使用 `bind()`，只是把它存起来：什么也不会跟随。它的 repr `<unassigned binding ...>` 会暴露这一点。
- 控件自己导航的属性，例如面板的 `path`，不能被绑定：它随着用户的移动而被赋值。请改为给它一个初始值。

## 副作用

副作用（effect）会立即运行一次（它由此得知自己读取了哪些值），然后在其中任何值变化后再次运行。它在**事件批次之后、绘制之前**运行，绝不会在处理函数的中途运行。它可以赋值，可以通过线程读取磁盘，也可以做其他任何事。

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

对于任何可能被移除后又放回的控件，**副作用应放在 `mounted()` 中**：[`remove()`](../../reference/navkit/widget.md#widgetremove) 会释放整个子树的副作用，而放回的控件会再次挂载。`effect()` 返回一个句柄，调用其 `dispose()` 可以提前停止它。

用 [`peek(obj, Class.attr)`](../../reference/navkit/reactive.md#peek) 在副作用内部读取一个值而不依赖它，通常是副作用即将赋值的那个属性。

## 不借助应用程序进行测试

没有运行中的循环时，没有谁会清空排队的副作用。直接修改模型的测试要在断言之前调用 [`settle()`](../../reference/navigator/testing.md#settle)。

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
