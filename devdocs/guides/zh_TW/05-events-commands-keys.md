<!-- source: 720aa5a61f92 -->
# 事件、命令與按鍵

輸入會向下傳到擁有焦點的控制項（widget）；控制項自己的事件則從它向上傳。命令是使用者透過按鍵、選單或按鈕要求的事件，不論鍵盤焦點在哪裡都一樣。

## 事件及其處理常式

[`Event`](../../reference/navkit/events.md#event) 是凍結（frozen）的 dataclass。它的處理常式名稱由類別名稱推導而來：去掉 `Event`，把其餘部分轉成 snake_case，再加上前綴 `on_`。

| 事件 | 處理常式 |
|---|---|
| `KeyEvent` | `on_key` |
| `MouseClickEvent` | `on_mouse_click` |
| `DoubleClickEvent` | `on_double_click` |
| `PasteEvent` | `on_paste` |
| `ClickEvent`（您自己的） | `on_click` |
| `MakeDirectory`（一個命令） | `on_make_directory` |

每個處理常式都是 `async def`，處理了事件時傳回 `True`。

## 發出自己的事件

宣告事件，把它列入控制項的 `emits`，再用 [`emit()`](../../reference/navkit/widget.md#widgetemit) 發出。事件先送到控制項本身，再依序送到每個祖先，最後送到應用程式，在第一個傳回 `True` 的處理常式處停止。

```python
from dataclasses import dataclass

from navkit.events import Event


@dataclass(frozen=True, slots=True)
class PickedEvent(Event):  # handled by on_picked
    name: str
```

<!-- test -->
```python
from navkit.application import Application
from navkit.events import Event, KeyEvent
from navkit.widget import Widget
from navigator.testing import FakeTerminal, run_app


class PickedEvent(Event):  # no fields, so no @dataclass needed
    pass


class Chooser(Widget):
    emits = (PickedEvent,)

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.can_focus = True

    async def on_key(self, event):
        if event.matches("enter"):
            await self.emit(PickedEvent())
            return True
        return False


class Window(Widget):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.picked = 0
        self.chooser = self.add(Chooser())

    async def on_picked(self, event):
        self.picked += 1
        return True


window = Window()
app = Application(window, terminal=FakeTerminal())
window.chooser.focus()
run_app(app, [KeyEvent("enter")])
assert window.picked == 1
```

標記依子控制項的 id 把它的事件接到一個方法：`on_<id>_<event>`（見 [`.nml` 語言](07-nml-syntax.md)）。

## 命令

[`Command`](../../reference/navkit/commands.md#command) 是帶有 `title` 的事件，供選單和按鍵列使用。它從擁有焦點的控制項向外發出，所以**由最近的、具有該處理常式的控制項執行它**，不論按鍵是誰繫結的。

```python
from dataclasses import dataclass

from navkit.commands import Command


class MakeDirectory(Command):
    title = "Make directory"
    key_title = "MkDir"  # shorter, for the key bar


@dataclass(frozen=True, slots=True)
class GoTo(Command):  # a command with fields is a dataclass
    title = "Go to"
    line: int = 0
```

## 按鍵表

控制項的 `keys` 把按鍵規格對應到命令。按鍵送到焦點路徑上的控制項時，會先查它的按鍵表，再交給它的 `on_key`。按鍵表沿類別階層向下合併，子類別的繫結優先。

<!-- test -->
```python
from navkit.application import Application
from navkit.commands import Command
from navkit.events import KeyEvent
from navkit.widget import Widget
from navigator.testing import FakeTerminal, run_app


class Save(Command):
    title = "Save"


class Editor(Widget):
    keys = {"ctrl+s": Save, "f2": Save}

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.can_focus = True
        self.saved = 0
        self.modified = False

    def refusal(self, command):
        if isinstance(command, Save) and not self.modified:
            return "Nothing to save"
        return ""

    async def on_save(self, command):
        self.saved += 1
        self.modified = False
        return True

    async def on_key(self, event):
        if event.is_printable:
            self.modified = True
            return True
        return False


editor = Editor()
app = Application(editor, terminal=FakeTerminal())
editor.focus()
run_app(app, [KeyEvent("f2"), KeyEvent("a", "a"), KeyEvent("s", ctrl=True)])
assert editor.saved == 1  # the first F2 found Save disabled, so the key fell through
assert not app.command_enabled(Save)
```

- **按鍵規格**一律小寫，修飾鍵依 `ctrl+alt+shift+super` 的順序；空白鍵寫成 `space`，`+` 寫成 `plus`。組合鍵序列（chord）是以空格分隔的多個按鍵：`"ctrl+k b"`。不可能對應到任何按鍵的規格，在建立類別時就會被拒絕。
- **沒有人處理的命令是停用的**，停用命令的按鍵會繼續往下傳，就像沒有繫結一樣。
- **由最近的處理常式決定**。覆寫 [`refusal(command)`](../../reference/navkit/widget.md#widgetrefusal) 說明為何不能執行（變灰的選單項目或按鍵列項目會把它顯示為工具提示）；[`enables()`](../../reference/navkit/widget.md#widgetenables) 就是 `not refusal(...)`。
- [`checks(command)`](../../reference/navkit/widget.md#widgetchecks) 對切換型命令傳回 `True`/`False`，選單會把它顯示為勾號；其他情況傳回 `None`。
- 這些都要從反應式狀態讀取：選單和按鍵列每個畫格都會詢問它們。

在標記中，按鍵表是根區塊上的 `keys:` 區塊：

```nml
from navkit.widget import Widget
from navml.widgets.dialog.commands import Cancel, Default

Picker(Widget):
    keys:
        escape: Cancel
        enter: Default
```

## 應用程式的按鍵表

`Application.keys` 會在任何控制項之前被查詢，用於必須在任何地方都有效的按鍵，並且**在有強制回應（modal）視窗開啟時讓開**。應用程式自己的 `on_key` 會在這張表之後、控制項之前看到按鍵。

```python
from navkit.application import Application
from navkit.commands import Command


class Quit(Command):
    title = "Quit"


class MyApp(Application):
    keys = {"alt+x": Quit, "f10": OpenMenu}

    async def on_quit(self, command):
        self.exit()
        return True
```

## 從程式碼執行命令

[`run_command(binding, start=None)`](../../reference/navkit/app/input.md#inputrun_command) 會像按下了命令的按鍵一樣要求執行該命令；選單項目和按鍵列按鈕都呼叫它。[`command_enabled()`](../../reference/navkit/app/input.md#inputcommand_enabled) 和 [`command_checked()`](../../reference/navkit/app/input.md#inputcommand_checked) 回答選單需要顯示的資訊。

```python
async def on_mouse_click(self, event):
    if event.action == "press":
        await self.application.run_command(GoTo(line=1))
        return True
    return False
```

## 按鍵列

Navigator 的按鍵列是從繫結讀出來的：[`app.bindings()`](../../reference/navkit/app/input.md#inputbindings) 是從目前鍵盤所在之處能要求命令的所有按鍵，最近的在前。[`key_label()`](../../reference/navkit/commands.md#key_label) 把按鍵拼成顯示用的文字，[`key_for()`](../../reference/navkit/commands.md#key_for) 找出執行某個命令的按鍵。

<!-- test -->
```python
from navkit.application import Application
from navkit.commands import Command, key_for, key_label
from navkit.widget import Widget


class View(Command):
    title = "View"


class Edit(Command):
    title = "Edit"


class Files(Widget):
    keys = {"f3": View, "f4": Edit}

    async def on_view(self, command):
        return True


files = Files()
app = Application(files)
files.can_focus = True
files.focus()
assert {key: type(command) for key, command in app.bindings().items()} == {"f3": View, "f4": Edit}
assert app.command_enabled(View) and not app.command_enabled(Edit)  # nobody handles Edit
assert key_label(key_for(app, View)) == "F3"
```

因此按鍵列會完整顯示 *F3 檢視*，而 *F4 編輯* 則變灰。控制項不經按鍵表而自行接收的按鍵（清單的 Space、某個模式下的方向鍵）由 [`key_hints()`](../../reference/navkit/widget.md#widgetkey_hints) 以 `(label, caption)` 配對提供給按鍵列。每個按鍵提示都屬於按鍵列，絕不放在視窗的邊框上。
