<!-- source: 80b88576cd08 -->
# 控件

[`Widget`](../../reference/navkit/widget.md#widget) 是树中的一个矩形。它绘制自己的单元格，可以接收键盘输入，并接收指向它的鼠标事件。屏幕上的一切，从面板一行的边框到整个桌面，都是控件。

## 几何

`x`、`y`、`width` 和 `height` 是响应式的，并且**相对于父控件**。根控件位于屏幕原点。

```python
from navkit.widget import Widget

box = Widget(x=2, y=1, width=30, height=8, name="box")
```

每次调整大小时，应用程序都会对根控件调用 [`layout(width, height)`](../../reference/navkit/widget.md#widgetlayout)。默认情况下，控件占据整个区域并把它交给子控件，但会避开带有绑定的那些边。因此**从 Python 放置的控件要绑定它的边**，而不是给它们赋值，否则第一次布局就会让它和父控件一样大：

```python
from navkit.reactive import bind

popup.pin_rect(10, 3, 40, 12)            # fixed rectangle
overlay.fill_parent()                    # follows the parent's size
status.height = bind(lambda w: 1)        # a size of its own ...
status.pin_edges(left=0, right=0, bottom=0)  # ... and insets from the parent's edges
```

[`pin_rect()`](../../reference/navkit/widget.md#widgetpin_rect)、[`fill_parent()`](../../reference/navkit/widget.md#widgetfill_parent) 和 [`pin_edges()`](../../reference/navkit/widget.md#widgetpin_edges) 是[绑定](04-reactive.md)的简写；其他任何形状都用你自己的 `bind()`：

```python
sidebar.width = bind(lambda w: w.parent.width // 3)
```

在标记中，几何写成属性和 `anchors:`，并且全部是绑定的。

## 绘制

[`render(surface)`](../../reference/navkit/widget.md#widgetrender) 绘制控件本身，但不绘制它的子控件。[`Surface`](../../reference/navkit/screen.md#surface) 恰好覆盖该控件，所以从 `0, 0` 开始绘制；控件之外的区域无法触及。

```python
from navkit.screen import DOUBLE_BOX


class Frame(Widget):
    parts = ("title",)

    def render(self, surface):
        surface.draw_box(0, 0, self.width, self.height, self.style, charset=DOUBLE_BOX, fill=" ")
        caption = " Files "
        surface.draw_text((self.width - len(caption)) // 2, 0, caption, self.part_style("title"))
```

- [`fill(x, y, w, h, char, style)`](../../reference/navkit/screen.md#surfacefill) 填充一个矩形。
- [`draw_text(x, y, text, style, max_width)`](../../reference/navkit/screen.md#surfacedraw_text) 绘制一个字符串，并返回所用的单元格数。
- [`draw_runs(x, y, runs, max_width)`](../../reference/navkit/screen.md#surfacedraw_runs) 用多种样式绘制一个字符串，样式以 `(text, style)` 对的形式给出。
- [`draw_box(x, y, w, h, style, charset=, fill=)`](../../reference/navkit/screen.md#surfacedraw_box) 绘制一个边框。

**用 `draw_text`/`draw_runs` 绘制文本，绝不要逐个单元格绘制。** 它们负责希伯来文和阿拉伯文的排版、宽字符和组合符号，并在从右到左的屏幕上镜像。带高亮字母的标题是一次 `draw_runs` 调用：

```python
surface.draw_runs(1, 0, [("~", normal), ("C", hot), ("opy", normal)])
```

颜色来自样式表：控件本身用 `self.style`，它绘制的某个命名部件用 `self.part_style("row", selected=True)`（参见[样式表](06-stylesheets.md)）。[`render_after()`](../../reference/navkit/widget.md#widgetrender_after) 在子控件之上绘制，用于必须位于最上层的装饰。

## 控件树

[`add(child)`](../../reference/navkit/widget.md#widgetadd) 追加并返回子控件；最后一个子控件位于最上层。[`remove(child)`](../../reference/navkit/widget.md#widgetremove) 把它及其下的一切分离出去。`parent` 和 `children` 顾名思义。

```python
window = desktop.add(Window())
desktop.raise_child(window)   # reorder; never remove and re-add to raise
desktop.remove(window)
```

也可以在构造函数中给子控件指定父控件：`Label(parent=dialog)`。

## 生命周期：`mounted()` 和 `unmounting()`

控件在应用程序的树中时处于*已挂载*状态（[`is_mounted`](../../reference/navkit/widget.md#widgetis_mounted)）。[`mounted()`](../../reference/navkit/widget.md#widgetmounted) 在它加入后调用（先父后子）；[`unmounting()`](../../reference/navkit/widget.md#widgetunmounting) 在它离开前调用（先子后父）。两者都是普通的同步方法。

```python
class Clock(Widget):
    def mounted(self):
        # The application, the stylesheet and the size are all there now.
        self._timer = self.application.call_every(1, self._tick)

    def unmounting(self):
        # Release what the reactive layer does not own: timers, processes, files.
        self._timer.cancel()

    async def _tick(self):
        self.invalidate()
```

副作用也在 `mounted()` 中创建；`remove()` 会释放它们（参见[响应式值](04-reactive.md)）。

## 焦点

按键交给 [`Application.focused`](../../reference/navkit/application.md#applicationfocused)。想接收按键的控件设置 `can_focus = True`，并用 [`focus()`](../../reference/navkit/widget.md#widgetfocus) 获取键盘。[`focus_next()`](../../reference/navkit/app/focus.md#focusfocus_next) 沿 Tab 顺序移动（按树的顺序排列的可见、可获得焦点的控件）。

按键先交给拥有焦点的控件，然后依次交给它的每个祖先，直到某个处理函数返回 `True`。没有控件拥有焦点时，按键只到达根控件。

```python
field = dialog.add(InputLine())
field.can_focus = True        # InputLine already does this
field.focus()                 # False if it cannot take focus now
assert field.focused          # computed; also the :focused state in a stylesheet
```

在 `__init__` 中或用标记设置 `can_focus`，绝不要写成普通的类属性：那会遮蔽响应式属性。

## 按键和鼠标

`on_key` 收到一个 [`KeyEvent`](../../reference/navkit/events.md#keyevent)：`name` 是完整的按键（`"ctrl+shift+f6"`），`matches()` 与按键描述进行比较，`char` 是输入的文本，`is_printable` 表示是否应插入它。

```python
async def on_key(self, event):
    if event.matches("ctrl+y"):
        self.delete_line()
    elif event.is_printable:
        self.insert(event.char)
    else:
        return False  # not ours: let the ancestors have it
    return True
```

`on_mouse_click` 收到一个 [`MouseClickEvent`](../../reference/navkit/events.md#mouseclickevent)，坐标是**控件自己的坐标**。它包括所有鼠标报告，移动和滚轮也在内，所以要检查 `action` 和 `button`。双击在其按下之后作为 `DoubleClickEvent`（`on_double_click`）到达；粘贴作为 `PasteEvent`（`on_paste`）到达，像按键一样沿焦点路径传递。

```python
async def on_mouse_click(self, event):
    if event.button == "left" and event.action == "press":
        self.cursor = event.y
        return True
    if event.is_wheel:
        self.scroll(-3 if event.button == "wheel_up" else 3)
        return True
    return False
```

绑定到命令的按键比冗长的 `on_key` 更合适；参见[事件、命令和按键](05-events-commands-keys.md)。

## 模态控件和覆盖层

[`Application.overlay(widget)`](../../reference/navkit/app/focus.md#focusoverlay) 把一个控件添加为根控件的最后一个子控件，位于一切之上。`modal = True` 的控件在挂载期间接收所有输入：焦点留在它内部，在它之外的点击不会到达任何地方，应用程序自己的按键表也让到一边。移除它会把焦点交还回去。

<!-- test -->
```python
from navkit.application import Application
from navkit.events import KeyEvent
from navkit.widget import Widget
from navigator.testing import FakeTerminal, run_app


class Popup(Widget):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.modal = True
        self.can_focus = True

    def render(self, surface):
        surface.draw_box(0, 0, self.width, self.height, self.style, fill=" ")
        surface.draw_text(2, 1, "Esc closes", self.style)

    async def on_key(self, event):
        if event.matches("escape"):
            self.parent.remove(self)
        return True  # a modal keeps every key


class Screen(Widget):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.can_focus = True
        self.seen = []

    async def on_key(self, event):
        self.seen.append(event.name)
        if event.matches("f2"):
            popup = Popup()
            popup.pin_rect(5, 2, 20, 3)  # bound, or it would fill the screen
            self.application.overlay(popup)
        return True


screen = Screen()
app = Application(screen, terminal=FakeTerminal(40, 10))
screen.focus()
modals = []
run_app(app, [
    KeyEvent("f2"),
    lambda app: modals.append(app.modal),
    KeyEvent("a", "a"),          # goes to the popup, not to the screen
    KeyEvent("escape"),
    KeyEvent("b", "b"),          # back to the screen
])
assert isinstance(modals[0], Popup)
assert screen.seen == ["f2", "b"]
assert app.focused is screen and app.modal is None
```

对话框、窗口和菜单都建立在此基础上；navml 的 `Dialog.execute()` 把自己作为覆盖层显示，并在关闭时给出回答（[对话框和控件](09-dialogs-and-controls.md)）。出于与这里的弹出框相同的原因，对话框的几何必须是绑定的。

## 光标

只有当焦点路径上的某个控件请求时，才会显示终端的光标。[`cursor_position()`](../../reference/navkit/widget.md#widgetcursor_position) 返回控件自己坐标中的 `(x, y)`，或者 `None`。光标的形状是 [`caret`](../../reference/navkit/widget.md#widgetcaret) 样式属性。

<!-- test -->
```python
from navkit.application import Application
from navkit.events import KeyEvent
from navkit.reactive import reactive
from navkit.widget import Widget
from navigator.testing import FakeTerminal, run_app


class Line(Widget):
    text: str = reactive("")

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.can_focus = True

    def render(self, surface):
        surface.fill(0, 0, self.width, 1, " ", self.style)
        surface.draw_text(0, 0, self.text, self.style)

    def cursor_position(self):
        return (len(self.text), 0)

    async def on_key(self, event):
        if event.is_printable:
            self.text += event.char
            return True
        if event.matches("backspace"):
            self.text = self.text[:-1]
            return True
        return False


line = Line()
app = Application(line, terminal=FakeTerminal(20, 1))
line.focus()
run_app(app, [KeyEvent("h", "h"), KeyEvent("i", "i"), KeyEvent("x", "x"), KeyEvent("backspace")])
assert line.text == "hi"
assert line.cursor_position() == (2, 0)
```
