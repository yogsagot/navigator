<!-- source: 80b88576cd08 -->
# 控制項

[`Widget`](../../reference/navkit/widget.md#widget)（控制項）是樹中的一個矩形。它自行繪製自己的儲存格，可以接收鍵盤輸入，並接收指向它的滑鼠事件。螢幕上的一切，從面板列的框線到整個桌面，都是控制項。

## 幾何

`x`、`y`、`width` 和 `height` 都是反應式的，而且**相對於父控制項**。根控制項位於螢幕原點。

```python
from navkit.widget import Widget

box = Widget(x=2, y=1, width=30, height=8, name="box")
```

每次調整大小時，應用程式都會對根控制項呼叫 [`layout(width, height)`](../../reference/navkit/widget.md#widgetlayout)。預設情況下，控制項會佔滿整個區域並將其交給子控制項，但會避開任何帶有繫結的邊。因此，**從 Python 放置的控制項要繫結它的邊**，而不是指派值，否則第一次版面配置就會讓它和父控制項一樣大：

```python
from navkit.reactive import bind

popup.pin_rect(10, 3, 40, 12)            # fixed rectangle
overlay.fill_parent()                    # follows the parent's size
status.height = bind(lambda w: 1)        # a size of its own ...
status.pin_edges(left=0, right=0, bottom=0)  # ... and insets from the parent's edges
```

[`pin_rect()`](../../reference/navkit/widget.md#widgetpin_rect)、[`fill_parent()`](../../reference/navkit/widget.md#widgetfill_parent) 和 [`pin_edges()`](../../reference/navkit/widget.md#widgetpin_edges) 是[繫結](04-reactive.md)的簡寫；其他任何形狀都用您自己的 `bind()`：

```python
sidebar.width = bind(lambda w: w.parent.width // 3)
```

在標記中，幾何以屬性和 `anchors:` 撰寫，而且全部都是繫結。

## 繪製

[`render(surface)`](../../reference/navkit/widget.md#widgetrender) 繪製控制項本身，但不繪製其子控制項。[`Surface`](../../reference/navkit/screen.md#surface) 恰好涵蓋該控制項，因此從 `0, 0` 開始繪製；範圍之外的地方都碰不到。

```python
from navkit.screen import DOUBLE_BOX


class Frame(Widget):
    parts = ("title",)

    def render(self, surface):
        surface.draw_box(0, 0, self.width, self.height, self.style, charset=DOUBLE_BOX, fill=" ")
        caption = " Files "
        surface.draw_text((self.width - len(caption)) // 2, 0, caption, self.part_style("title"))
```

- [`fill(x, y, w, h, char, style)`](../../reference/navkit/screen.md#surfacefill) 填滿一個矩形。
- [`draw_text(x, y, text, style, max_width)`](../../reference/navkit/screen.md#surfacedraw_text) 繪製一個字串，並傳回使用的儲存格數。
- [`draw_runs(x, y, runs, max_width)`](../../reference/navkit/screen.md#surfacedraw_runs) 以多種樣式繪製一個字串，樣式以 `(text, style)` 配對給出。
- [`draw_box(x, y, w, h, style, charset=, fill=)`](../../reference/navkit/screen.md#surfacedraw_box) 繪製框線。

**文字要用 `draw_text`/`draw_runs` 繪製，絕不一次一個儲存格。** 它們會處理希伯來文和阿拉伯文的排列、全形字元與組合符號，並在從右到左的螢幕上鏡像。帶有醒目字母的標題是一次 `draw_runs` 呼叫：

```python
surface.draw_runs(1, 0, [("~", normal), ("C", hot), ("opy", normal)])
```

色彩來自樣式表：控制項本身用 `self.style`，它所繪製的具名部件用 `self.part_style("row", selected=True)`（請參閱[樣式表](06-stylesheets.md)）。[`render_after()`](../../reference/navkit/widget.md#widgetrender_after) 會繪製在子控制項之上，用於必須位於最上層的裝飾。

## 控制項樹

[`add(child)`](../../reference/navkit/widget.md#widgetadd) 附加並傳回子控制項；最後一個子控制項位於最上層。[`remove(child)`](../../reference/navkit/widget.md#widgetremove) 將它及其下的一切分離。`parent` 和 `children` 就如其名。

```python
window = desktop.add(Window())
desktop.raise_child(window)   # reorder; never remove and re-add to raise
desktop.remove(window)
```

也可以在建構函式中指定子控制項的父控制項：`Label(parent=dialog)`。

## 生命週期：`mounted()` 與 `unmounting()`

控制項在應用程式的樹中時處於*已掛載*狀態（[`is_mounted`](../../reference/navkit/widget.md#widgetis_mounted)）。[`mounted()`](../../reference/navkit/widget.md#widgetmounted) 在它加入後呼叫一次（父控制項先）；[`unmounting()`](../../reference/navkit/widget.md#widgetunmounting) 在它離開之前呼叫（子控制項先）。兩者都是一般的同步方法。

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

副作用也在 `mounted()` 中建立；`remove()` 會將其釋放（請參閱[反應式值](04-reactive.md)）。

## 焦點

按鍵送往 [`Application.focused`](../../reference/navkit/application.md#applicationfocused)。想接收按鍵的控制項要設定 `can_focus = True`，並以 [`focus()`](../../reference/navkit/widget.md#widgetfocus) 取得鍵盤。[`focus_next()`](../../reference/navkit/app/focus.md#focusfocus_next) 沿著 Tab 順序移動（可見且可取得焦點的控制項，依樹中順序）。

按鍵先送到擁有焦點的控制項，再依序送到它的每個祖先，直到某個處理常式傳回 `True`。沒有任何控制項擁有焦點時，按鍵只會送到根控制項。

```python
field = dialog.add(InputLine())
field.can_focus = True        # InputLine already does this
field.focus()                 # False if it cannot take focus now
assert field.focused          # computed; also the :focused state in a stylesheet
```

請在 `__init__` 中或以標記設定 `can_focus`，絕不要寫成一般的類別屬性：那會遮蔽反應式的那一個。

## 按鍵與滑鼠

`on_key` 收到一個 [`KeyEvent`](../../reference/navkit/events.md#keyevent)：`name` 是完整的按鍵（`"ctrl+shift+f6"`），`matches()` 與按鍵規格比較，`char` 是輸入的文字，`is_printable` 表示是否應插入它。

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

`on_mouse_click` 收到一個 [`MouseClickEvent`](../../reference/navkit/events.md#mouseclickevent)，座標是**控制項自己的座標**。它包含所有滑鼠回報，移動和滾輪也在內，因此要檢查 `action` 和 `button`。按兩下會在按下之後以 `DoubleClickEvent`（`on_double_click`）送達；貼上則以 `PasteEvent`（`on_paste`）送達，像按鍵一樣沿焦點路徑傳遞。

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

與其寫一個冗長的 `on_key`，將按鍵繫結到命令是更好的工具；請參閱[事件、命令與按鍵](05-events-commands-keys.md)。

## 強制回應控制項與覆蓋層

[`Application.overlay(widget)`](../../reference/navkit/app/focus.md#focusoverlay) 將控制項加為根控制項的最後一個子控制項，位於一切之上。`modal = True` 的控制項在掛載期間會接收所有輸入：焦點留在它內部，點在它外面的滑鼠動作不會送到任何地方，應用程式自己的按鍵表也會讓開。移除它時，焦點會交還回去。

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

對話方塊、視窗和選單都建立在此之上；navml 的 `Dialog.execute()` 會把自己覆蓋上去，並在關閉時給出回答（[對話方塊與控制項](09-dialogs-and-controls.md)）。基於與這裡的彈出視窗相同的理由，對話方塊的幾何必須是繫結的。

## 游標

只有在焦點路徑上的某個控制項要求時，終端機的游標才會顯示在那裡。[`cursor_position()`](../../reference/navkit/widget.md#widgetcursor_position) 以控制項自己的座標傳回 `(x, y)`，或傳回 `None`。游標的形狀由 [`caret`](../../reference/navkit/widget.md#widgetcaret) 樣式屬性決定。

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
