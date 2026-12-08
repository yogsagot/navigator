<!-- source: 5d5c54aadec6 -->
# Python에서 위젯 다루기

마크업이 하는 일은 모두 Python으로 할 수 있습니다. 마크업은 Python 코드를 생성할 뿐이기 때문입니다. 이 페이지에서는 코드로 위젯을 만들고, 바꾸고, 바인딩하고, 찾고, 포커스를 주고, 제거하며, 실수하기 쉬운 규칙들을 정리합니다.

## 생성하기

모든 [`Widget`](../../reference/navkit/widget.md#widget)은 지오메트리와 `parent`를 키워드 인수로 받습니다. 컴포넌트는 자신이 선언한 각 프로퍼티도 받습니다.

```python
from navkit.widget import Widget
from navml.widgets import Button, Dialog, Field, Label

root = Widget(width=80, height=24)
panel = Widget(parent=root, x=0, y=1, width=40, height=20)   # added to root
dialog = Dialog(title="Connect", buttons="ok-cancel", modal_width=50, modal_height=9)
host = Field(parent=dialog, x=2, y=2, width=46, label_text="~H~ost", label_width=8)
ok = Button("~G~o", parent=dialog, x=2, y=5, width=11, height=2, default=True)
```

컴포넌트의 마크업이 만드는 자식은 생성자가 끝난 뒤 이미 모두 있습니다. `dialog.ok`, `dialog.cancel`, `host.entry`가 그렇습니다.

## 추가와 배치

`parent.add(child)`(또는 생성자의 `parent=`)는 위젯을 붙입니다. 이미 화면에 있는 위젯에 추가하면 곧바로 레이아웃되고 마운트됩니다.

평범한 `Widget` 부모는 자식의 어느 변이 **바인딩**되어 있지 않는 한, 자식을 자기 크기에 맞게 배치합니다. 자식을 직접 배치하려면 바인딩하십시오.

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

마크업 컴포넌트(`Dialog`, `Window`)의 자식은 주어진 것을 그대로 유지합니다. 컴포넌트는 자식을 배치하지 않습니다.

## 직접 만든 위젯을 헤드리스로 실행하기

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

- 모든 `on_*` 핸들러는 `async def`입니다. 동기 핸들러는 클래스가 만들어질 때 거부됩니다.
- 핸들러는 이벤트를 소비했을 때 True를 반환합니다.
- 반응형 속성은 어디에서 쓰이든 그것을 읽은 모든 것을 다시 그립니다.

## 프로퍼티 바꾸기

반응형 속성에 대입하면 그것을 읽는 모든 것이 따라갑니다. 두 가지는 거부되거나 놓칩니다.

- **살아 있는 바인딩 위에 대입하면 예외가 발생합니다.** 먼저 `unbind()`하십시오.
- **컬렉션은 변경했다고 인정되려면 수정하지 말고 교체해야 합니다.** `w.items.append("new")`가 아니라 `w.items = [*w.items, "new"]`입니다.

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

`unbind()`는 속성을 문자열이 아니라 그 선언(`Widget.width`, `Label.text`)으로 지정합니다.

**양보하는(yielding)** 바인딩은 평범한 대입이 거부되는 대신 대체하는 기본값입니다. 마크업의 번역된 캡션은 이런 식으로 바인딩되며, 그래서 `text: "O~K~"` 위에 `dialog.ok.text = "~S~ave"`를 대입할 수 있습니다.

```python
from navkit.i18n import tr
from navkit.reactive import bind
from navml.widgets import Label

caption = Label()
caption.text = bind(lambda _o: tr("~N~ame"), yielding=True)   # follows the language
caption.text = "~T~itle"                                    # allowed: replaces it
```

위젯의 모양은 `inline_style`이나 `merge_style()`로 작성합니다. 위젯의 `style`은 계산된 값이라 대입할 수 없습니다.

## 이펙트는 `mounted()`에 둡니다

[`effect`](../../reference/navkit/reactive.md#effect)는 함수를 지금 실행하고, 그 함수가 읽은 것이 바뀔 때마다 다시 실행합니다. 위젯을 제거하면 그 이펙트가 정리되므로, 제거했다가 다시 넣을 수 있는 위젯(모든 대화 상자, 모든 창)은 붙을 때마다 실행되는 [`mounted()`](../../reference/navkit/widget.md#widgetmounted)에서 이펙트를 선언합니다. 반응형 그래프 바깥의 것(타이머, 프로세스)은 [`unmounting()`](../../reference/navkit/widget.md#widgetunmounting)에서 해제하십시오.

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

실행 중인 루프 밖에서는 변경과 이펙트가 한 일을 읽는 사이에 `navigator.testing`의 `settle()`을 호출하십시오.

## 위젯 찾기

쿼리 언어는 없습니다. 트리는 평범한 속성들입니다.

```python
def find_all(widget, kind):
    """Every widget of class *kind* under *widget*."""
    for child in widget.children:
        if isinstance(child, kind):
            yield child
        yield from find_all(child, kind)
```

| 찾을 것 | 사용할 것 |
|---|---|
| 마크업의 자식 | 속성으로서의 `id`: `dialog.ok`, `field.entry` |
| 트리 | `widget.children`, `widget.parent` |
| 애플리케이션 | `widget.application` (붙기 전에는 None) |
| 키보드를 가진 것 | `app.focused` |
| 맨 위의 대화 상자나 메뉴 | `app.modal` |
| 창들 | `desktop.windows()`, `desktop.active_window` |
| 대화 상자의 컨트롤 | `dialog.controls()` |

`Widget.name`은 스타일시트의 `#name` 선택자가 일치시키는 것이며, id가 아닙니다.

## 포커스

[`focus()`](../../reference/navkit/widget.md#widgetfocus)는 위젯에 키보드를 주고, 줄 수 있었는지를 응답합니다. 위젯은 `can_focus`를 가지고, 보이며, 비활성화되지 않고, 붙어 있어야 하며, 맨 위에 대화 상자가 있다면 그 안에 있어야 합니다. `app.focus_next()`와 `app.focus_next(reverse=True)`는 Tab과 Shift+Tab입니다.

**포커스는 보이는 것을 바꾸는 바로 그 호출에서 옮기십시오.** 이펙트에서 옮기면 안 됩니다. 이펙트는 이벤트 배치 전체가 끝난 뒤에야 실행되기 때문입니다.

```python
from navkit.widget import Widget


class Pages(Widget):
    def show_page(self, page: Widget, first: Widget) -> None:
        for child in self.children:
            child.visible = child is page
        first.focus()            # here, in this call
```

대화 상자나 창은 어느 컨트롤이 처음 키보드를 받을지를 마크업이나 키워드 인수의 `first_focus`로 정합니다.

## 제거하기

`parent.remove(child)`는 자식과 그 아래의 모든 것을 마운트 해제하고, 그것들의 `unmounting()`을 실행하고, 이펙트를 정리하며, 포커스가 그 안에 있었다면 포커스를 놓습니다. 이 위젯은 나중에 다시 추가할 수 있습니다.

```python
from navkit.widget import Widget

root = Widget(width=80, height=24)
note = Widget(parent=root)
root.remove(note)
assert note.parent is None
root.add(note)                    # back again; mounted() runs again
```

## 창과 대화 상자 닫기

```python
async def finish(dialog, window) -> None:
    dialog.close("done")          # execute() answers "done"
    dialog.close()                # ... or None, a cancel
    window.request_close()        # as the close icon: asks first if must_ask()
    window.close()                # at once
```

대화 상자나 창을 부모에서 직접 제거하지 마십시오. `close()`는 그것을 기다리는 쪽에 응답하고 다음 창을 활성화하는 일도 합니다.

## 핸들러에서 대화 상자 시작하기

대화 상자를 기다리는 핸들러는 프로그램을 멈추게 합니다. 대화 상자를 그리고 그 키를 전달해야 할 루프를 붙잡고 있기 때문입니다. 작업을 `spawn`으로 시작하고 반환하십시오.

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

`spawn`에는 실행 중인 애플리케이션이 필요합니다. 애플리케이션에 붙어 있지 않은 위젯에서는 예외를 발생시킵니다.
