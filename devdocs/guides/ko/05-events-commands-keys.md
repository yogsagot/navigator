<!-- source: 720aa5a61f92 -->
# 이벤트, 명령, 키

입력은 포커스를 가진 위젯까지 내려가고, 위젯 자신의 이벤트는 그 위젯에서 위로 올라갑니다. 명령은 키보드가 어디에 있든 사용자가 키, 메뉴 또는 단추로 요청하는 이벤트입니다.

## 이벤트와 그 핸들러

[`Event`](../../reference/navkit/events.md#event)는 frozen dataclass입니다. 핸들러 이름은 클래스 이름에서 만들어집니다. `Event`를 떼어 내고, 나머지를 snake_case로 바꾼 뒤, 앞에 `on_`을 붙입니다.

| 이벤트 | 핸들러 |
|---|---|
| `KeyEvent` | `on_key` |
| `MouseClickEvent` | `on_mouse_click` |
| `DoubleClickEvent` | `on_double_click` |
| `PasteEvent` | `on_paste` |
| `ClickEvent` (직접 만든 것) | `on_click` |
| `MakeDirectory` (명령) | `on_make_directory` |

모든 핸들러는 `async def`이며, 이벤트를 처리했으면 `True`를 반환합니다.

## 직접 이벤트 내보내기

이벤트를 선언하고, 위젯의 `emits`에 나열한 다음, [`emit()`](../../reference/navkit/widget.md#widgetemit)으로 내보냅니다. 이벤트는 위젯 자신에게, 그다음 각 조상에게, 그다음 애플리케이션에게 전달되며, `True`를 반환하는 첫 핸들러에서 멈춥니다.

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

마크업은 자식의 이벤트를 id를 통해 메서드에 연결합니다. `on_<id>_<event>`입니다([`.nml` 언어](07-nml-syntax.md) 참조).

## 명령

[`Command`](../../reference/navkit/commands.md#command)는 메뉴와 키 막대에 쓰이는 `title`을 가진 이벤트입니다. 포커스를 가진 위젯에서 바깥쪽으로 내보내지므로, 누가 키를 바인딩했든 **핸들러를 가진 가장 가까운 위젯이 명령을 실행합니다**.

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

## 키 테이블

위젯의 `keys`는 키 사양을 명령에 대응시킵니다. 키가 포커스 경로에 있는 위젯에 도달하면, 그 위젯의 `on_key`보다 먼저 테이블을 찾아봅니다. 테이블은 클래스 계층을 따라 내려가며 병합되고, 하위 클래스의 바인딩이 우선합니다.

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

- **키 사양**은 소문자이며, 수식 키는 `ctrl+alt+shift+super` 순서로 씁니다. 공백은 `space`, `+`는 `plus`입니다. 연속 키(chord)는 빈칸으로 구분한 키들입니다: `"ctrl+k b"`. 어떤 키와도 일치할 수 없는 사양은 클래스가 만들어질 때 거부됩니다.
- **아무도 처리하지 않는 명령은 비활성화되며**, 비활성화된 명령의 키는 바인딩되지 않은 것처럼 그냥 통과합니다.
- **가장 가까운 핸들러가 결정합니다.** 실행할 수 없는 이유를 말하려면 [`refusal(command)`](../../reference/navkit/widget.md#widgetrefusal)를 오버라이드합니다(회색으로 표시된 메뉴 항목이나 키 막대 항목이 그 이유를 툴팁으로 보여 줍니다). [`enables()`](../../reference/navkit/widget.md#widgetenables)는 `not refusal(...)`입니다.
- [`checks(command)`](../../reference/navkit/widget.md#widgetchecks)는 토글에 대해 `True`/`False`를 반환하며, 메뉴는 이를 체크 표시로 보여 줍니다. 그 밖의 경우에는 `None`을 반환합니다.
- 이 값들은 반응형 상태에서 읽으십시오. 메뉴와 키 막대가 매 프레임마다 물어봅니다.

마크업에서는 루트의 `keys:` 블록이 테이블입니다.

```nml
from navkit.widget import Widget
from navml.widgets.dialog.commands import Cancel, Default

Picker(Widget):
    keys:
        escape: Cancel
        enter: Default
```

## 애플리케이션의 테이블

`Application.keys`는 어디서나 동작해야 하는 키를 위해 어떤 위젯보다도 먼저 확인되며, **모달이 떠 있는 동안에는 물러나 있습니다**. 애플리케이션 자신의 `on_key`는 이 테이블 다음, 위젯들보다 먼저 키를 봅니다.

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

## 코드에서 명령 실행하기

[`run_command(binding, start=None)`](../../reference/navkit/app/input.md#inputrun_command)는 마치 해당 키가 눌린 것처럼 명령을 요청합니다. 메뉴 항목과 키 막대 단추가 이것을 호출합니다. [`command_enabled()`](../../reference/navkit/app/input.md#inputcommand_enabled)와 [`command_checked()`](../../reference/navkit/app/input.md#inputcommand_checked)는 메뉴가 보여 줘야 할 것에 답합니다.

```python
async def on_mouse_click(self, event):
    if event.action == "press":
        await self.application.run_command(GoTo(line=1))
        return True
    return False
```

## 키 막대

Navigator의 키 막대는 바인딩에서 읽어 냅니다. [`app.bindings()`](../../reference/navkit/app/input.md#inputbindings)는 지금 키보드가 있는 곳에서 명령을 요청하는 모든 키이며, 가장 가까운 것이 먼저 옵니다. [`key_label()`](../../reference/navkit/commands.md#key_label)은 키를 표시용으로 표기하고, [`key_for()`](../../reference/navkit/commands.md#key_for)는 명령을 실행하는 키를 찾습니다.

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

그래서 키 막대는 *F3 View*를 온전히, *F4 Edit*를 회색으로 보여 줍니다. 위젯이 테이블 없이 받는 키(목록의 Space, 어떤 모드의 화살표 키)는 [`key_hints()`](../../reference/navkit/widget.md#widgetkey_hints)가 `(label, caption)` 쌍으로 키 막대에 제공합니다. 키 힌트는 모두 키 막대에 두며, 절대 창의 테두리에 두지 않습니다.
