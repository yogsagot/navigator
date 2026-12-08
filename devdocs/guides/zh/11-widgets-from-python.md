<!-- source: 5d5c54aadec6 -->
# 从 Python 使用控件

标记能做的一切都可以用 Python 完成：标记只是生成 Python 代码。本页在代码中构建、修改、绑定、查找控件，给控件焦点并移除控件，最后总结那些容易踩坑的规则。

## 构造

每个 [`Widget`](../../reference/navkit/widget.md#widget) 都以关键字参数接受其几何位置和 `parent`。组件还接受它声明的每个属性：

```python
from navkit.widget import Widget
from navml.widgets import Button, Dialog, Field, Label

root = Widget(width=80, height=24)
panel = Widget(parent=root, x=0, y=1, width=40, height=20)   # added to root
dialog = Dialog(title="Connect", buttons="ok-cancel", modal_width=50, modal_height=9)
host = Field(parent=dialog, x=2, y=2, width=46, label_text="~H~ost", label_width=8)
ok = Button("~G~o", parent=dialog, x=2, y=5, width=11, height=2, default=True)
```

组件标记所构建的每个子控件在构造函数返回后就已经存在：`dialog.ok`、`dialog.cancel`、`host.entry`。

## 添加和放置

`parent.add(child)`（或构造函数中的 `parent=`）挂接一个控件。如果添加到已经显示在屏幕上的控件中，它会立即被布局并挂载。

普通的 `Widget` 父控件会把子控件布局到自己的尺寸中，除非子控件的某条边是**绑定的**。要自己放置子控件，就绑定它：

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

标记组件（`Dialog`、`Window`）的子控件保持给定的值：组件从不对其子控件进行布局。

## 自己的控件，无界面运行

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

- 每个 `on_*` 处理函数都是 `async def`；同步的处理函数在创建类时就会被拒绝。
- 处理函数消费了事件时返回 True。
- 在任何地方写入的响应式属性，都会让读取过它的内容重绘。

## 修改属性

给响应式属性赋值，读取它的一切都会随之更新。有两件事会被拒绝或被忽略：

- **在活动的绑定上赋值会抛出异常。** 先对它 `unbind()`。
- **集合必须被替换，而不是原地修改**，才算作发生了变化：`w.items = [*w.items, "new"]`，绝不要 `w.items.append("new")`。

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

`unbind()` 用属性的声明（`Widget.width`、`Label.text`）指定属性，而不是用字符串。

**让位**（yielding）绑定是一个默认值，普通赋值会替换它而不是被拒绝。标记中已翻译的标题就是这样绑定的，所以 `dialog.ok.text = "~S~ave"` 能覆盖 `text: "O~K~"`：

```python
from navkit.i18n import tr
from navkit.reactive import bind
from navml.widgets import Label

caption = Label()
caption.text = bind(lambda _o: tr("~N~ame"), yielding=True)   # follows the language
caption.text = "~T~itle"                                    # allowed: replaces it
```

控件的外观用 `inline_style` 或 `merge_style()` 编写；它的 `style` 是计算值，不能被赋值。

## 副作用属于 `mounted()`

[`effect`](../../reference/navkit/reactive.md#effect) 立即运行一个函数，并在它读取过的内容变化时再次运行。移除控件会销毁它的副作用，所以可以被移除再放回的控件（每个对话框、每个窗口）在 [`mounted()`](../../reference/navkit/widget.md#widgetmounted) 中声明副作用，该方法在每次挂接时都会运行。响应式图之外的东西（定时器、进程）在 [`unmounting()`](../../reference/navkit/widget.md#widgetunmounting) 中释放。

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

在运行中的循环之外，在修改和读取副作用的结果之间调用 `navigator.testing` 中的 `settle()`。

## 查找控件

没有查询语言；控件树就是普通的属性。

```python
def find_all(widget, kind):
    """Every widget of class *kind* under *widget*."""
    for child in widget.children:
        if isinstance(child, kind):
            yield child
        yield from find_all(child, kind)
```

| 要找的 | 用法 |
|---|---|
| 标记中的子控件 | 以它的 `id` 作为属性：`dialog.ok`、`field.entry` |
| 控件树 | `widget.children`、`widget.parent` |
| 应用程序 | `widget.application`（挂接之前为 None） |
| 拥有键盘的控件 | `app.focused` |
| 最上面的对话框或菜单 | `app.modal` |
| 窗口 | `desktop.windows()`、`desktop.active_window` |
| 对话框的控件 | `dialog.controls()` |

`Widget.name` 是样式表中 `#name` 选择器匹配的对象；它不是 id。

## 焦点

[`focus()`](../../reference/navkit/widget.md#widgetfocus) 把键盘交给控件，并返回是否成功：控件必须有 `can_focus`、可见、未禁用、已挂接，并且如果有最上面的对话框，还必须在该对话框之内。`app.focus_next()` 和 `app.focus_next(reverse=True)` 就是 Tab 和 Shift+Tab。

**在改变显示内容的同一次调用中移动焦点**，绝不要从副作用中移动，因为副作用要等整个批次的事件处理完之后才运行：

```python
from navkit.widget import Widget


class Pages(Widget):
    def show_page(self, page: Widget, first: Widget) -> None:
        for child in self.children:
            child.visible = child is page
        first.focus()            # here, in this call
```

对话框或窗口用 `first_focus` 指定首先获得键盘的控件，可以写在标记中，也可以作为关键字参数。

## 移除

`parent.remove(child)` 卸载该子控件及其下的一切，运行它们的 `unmounting()`，销毁它们的副作用，如果焦点在其中则移走焦点。该控件以后可以再次添加。

```python
from navkit.widget import Widget

root = Widget(width=80, height=24)
note = Widget(parent=root)
root.remove(note)
assert note.parent is None
root.add(note)                    # back again; mounted() runs again
```

## 关闭窗口和对话框

```python
async def finish(dialog, window) -> None:
    dialog.close("done")          # execute() answers "done"
    dialog.close()                # ... or None, a cancel
    window.request_close()        # as the close icon: asks first if must_ask()
    window.close()                # at once
```

绝不要手动把对话框或窗口从其父控件中移除：`close()` 还会把结果交给正在 await 它的代码，并激活下一个窗口。

## 从处理函数启动对话框

await 对话框的处理函数会让程序卡死：它占用着本该绘制对话框并传递其按键的循环。用 `spawn` 启动工作，然后返回：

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

`spawn` 需要一个运行中的应用程序；在没有挂接到应用程序的控件上调用它会抛出异常。
