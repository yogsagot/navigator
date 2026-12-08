<!-- source: 5d5c54aadec6 -->
# 從 Python 使用控制項

標記能做的一切都可以用 Python 完成：標記只是產生 Python 程式碼。本頁在程式碼中建立、變更、繫結、尋找、聚焦和移除控制項，最後整理出那些容易踩到的規則。

## 建構

每個 [`Widget`](../../reference/navkit/widget.md#widget) 都以關鍵字引數接收它的幾何位置和 `parent`。元件還會接收它宣告的每一個屬性：

```python
from navkit.widget import Widget
from navml.widgets import Button, Dialog, Field, Label

root = Widget(width=80, height=24)
panel = Widget(parent=root, x=0, y=1, width=40, height=20)   # added to root
dialog = Dialog(title="Connect", buttons="ok-cancel", modal_width=50, modal_height=9)
host = Field(parent=dialog, x=2, y=2, width=46, label_text="~H~ost", label_width=8)
ok = Button("~G~o", parent=dialog, x=2, y=5, width=11, height=2, default=True)
```

元件的標記所建立的每一個子項，在建構函式執行完之後就已經存在：`dialog.ok`、`dialog.cancel`、`host.entry`。

## 加入與放置

`parent.add(child)`（或建構函式中的 `parent=`）會附加一個控制項。如果加入的對象已經在螢幕上，控制項會立刻完成版面配置並掛載。

一般的 `Widget` 父項會把子項配置到自己的大小之內，除非某一邊是**繫結的**。要自己放置子項，就繫結它：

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

標記元件（`Dialog`、`Window`）的子項會保持所給定的位置：元件從不替子項做版面配置。

## 自己的控制項，以無畫面方式執行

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

- 每個 `on_*` 處理常式都是 `async def`；同步的處理常式在類別建立時就會被拒絕。
- 處理常式在消耗了事件時傳回 True。
- 反應式屬性不論在哪裡被寫入，都會重繪讀取過它的一切。

## 變更屬性

對反應式屬性賦值，讀取它的一切都會跟著改變。有兩種情況會被拒絕或被遺漏：

- **對生效中的繫結賦值會引發例外。** 先 `unbind()` 它。
- **集合必須被取代，而不是就地修改**，才算是變更：`w.items = [*w.items, "new"]`，絕不是 `w.items.append("new")`。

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

`unbind()` 以宣告（`Widget.width`、`Label.text`）指定屬性，而不是用字串。

**讓步式** (yielding) 繫結是一種預設值，一般的賦值會取代它，而不是被拒絕。標記中經過翻譯的標題就是這樣繫結的，所以 `dialog.ok.text = "~S~ave"` 可以覆蓋 `text: "O~K~"`：

```python
from navkit.i18n import tr
from navkit.reactive import bind
from navml.widgets import Label

caption = Label()
caption.text = bind(lambda _o: tr("~N~ame"), yielding=True)   # follows the language
caption.text = "~T~itle"                                    # allowed: replaces it
```

控制項的外觀用 `inline_style` 或 `merge_style()` 撰寫；它的 `style` 是計算值，不能賦值。

## 副作用屬於 `mounted()`

[`effect`](../../reference/navkit/reactive.md#effect) 會立即執行一個函式，並在它讀取的內容改變時再次執行。移除控制項會清除它的副作用，所以可以被移除再放回去的控制項（每個對話方塊、每個視窗）要在 [`mounted()`](../../reference/navkit/widget.md#widgetmounted) 中宣告副作用，它在每次附加時都會執行。反應式圖之外的任何東西（計時器、行程）則在 [`unmounting()`](../../reference/navkit/widget.md#widgetunmounting) 中釋放。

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

在執行中的迴圈之外，請在變更與讀取副作用的結果之間，呼叫 `navigator.testing` 的 `settle()`。

## 尋找控制項

沒有查詢語言；樹狀結構就是一般的屬性。

```python
def find_all(widget, kind):
    """Every widget of class *kind* under *widget*."""
    for child in widget.children:
        if isinstance(child, kind):
            yield child
        yield from find_all(child, kind)
```

| 要取得 | 使用 |
|---|---|
| 標記中的子項 | 以它的 `id` 作為屬性：`dialog.ok`、`field.entry` |
| 樹狀結構 | `widget.children`、`widget.parent` |
| 應用程式 | `widget.application`（附加之前為 None） |
| 擁有鍵盤的控制項 | `app.focused` |
| 最上層的對話方塊或選單 | `app.modal` |
| 視窗 | `desktop.windows()`、`desktop.active_window` |
| 對話方塊中的控制項 | `dialog.controls()` |

`Widget.name` 是樣式表中 `#name` 選擇器所比對的對象；它不是 id。

## 焦點

[`focus()`](../../reference/navkit/widget.md#widgetfocus) 把鍵盤交給控制項，並回答是否成功：控制項必須有 `can_focus`、可見、未停用、已附加，而且如果有最上層的對話方塊，就必須在那個對話方塊之內。`app.focus_next()` 和 `app.focus_next(reverse=True)` 就是 Tab 和 Shift+Tab。

**在變更顯示內容的同一次呼叫中移動焦點**，絕不要在副作用中移動，因為副作用要等整個事件批次處理完才會執行：

```python
from navkit.widget import Widget


class Pages(Widget):
    def show_page(self, page: Widget, first: Widget) -> None:
        for child in self.children:
            child.visible = child is page
        first.focus()            # here, in this call
```

對話方塊或視窗以 `first_focus` 指定哪個控制項先取得鍵盤，可以寫在標記中，也可以作為關鍵字引數。

## 移除

`parent.remove(child)` 會卸載子項及其下的一切，執行它們的 `unmounting()`，清除它們的副作用，並在焦點位於其中時移除焦點。之後可以再次加入這個控制項。

```python
from navkit.widget import Widget

root = Widget(width=80, height=24)
note = Widget(parent=root)
root.remove(note)
assert note.parent is None
root.add(note)                    # back again; mounted() runs again
```

## 關閉視窗與對話方塊

```python
async def finish(dialog, window) -> None:
    dialog.close("done")          # execute() answers "done"
    dialog.close()                # ... or None, a cancel
    window.request_close()        # as the close icon: asks first if must_ask()
    window.close()                # at once
```

絕不要親手把對話方塊或視窗從它的父項移除：`close()` 還會回覆正在 await 它的一方，並啟用下一個視窗。

## 從處理常式啟動對話方塊

await 對話方塊的處理常式會讓程式凍結：它佔住了本該繪製對話方塊並傳遞其按鍵的迴圈。請用 `spawn` 啟動工作，然後傳回：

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

`spawn` 需要一個執行中的應用程式；在沒有附加到應用程式的控制項上呼叫會引發例外。
