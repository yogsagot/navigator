<!-- source: 80b88576cd08 -->
# 위젯

[`Widget`](../../reference/navkit/widget.md#widget)은 트리 안의 사각형입니다. 자기 셀을 스스로 그리고, 키보드를
받을 수 있으며, 자신을 향한 마우스 이벤트를 받습니다. 패널 행의 테두리부터 데스크톱 전체까지, 화면의 모든 것이
위젯입니다.

## 지오메트리

`x`, `y`, `width`, `height`는 반응형이며 **부모를 기준으로 한** 값입니다. 루트는 화면의 원점에 있습니다.

```python
from navkit.widget import Widget

box = Widget(x=2, y=1, width=30, height=8, name="box")
```

애플리케이션은 크기가 바뀔 때마다 루트에서 [`layout(width, height)`](../../reference/navkit/widget.md#widgetlayout)를
호출합니다. 기본적으로 위젯은 영역 전체를 차지하고 그것을 자식에게 넘기는데, 바인딩이 걸린 변은 건드리지 않습니다.
그래서 **Python에서 배치하는 위젯은 변에 값을 대입하지 말고 바인딩해야** 합니다. 그렇지 않으면 첫 레이아웃에서
부모만큼 커집니다.

```python
from navkit.reactive import bind

popup.pin_rect(10, 3, 40, 12)            # fixed rectangle
overlay.fill_parent()                    # follows the parent's size
status.height = bind(lambda w: 1)        # a size of its own ...
status.pin_edges(left=0, right=0, bottom=0)  # ... and insets from the parent's edges
```

[`pin_rect()`](../../reference/navkit/widget.md#widgetpin_rect),
[`fill_parent()`](../../reference/navkit/widget.md#widgetfill_parent),
[`pin_edges()`](../../reference/navkit/widget.md#widgetpin_edges)는 [바인딩](04-reactive.md)의 줄임말입니다. 그 밖의
모양은 직접 쓰는 `bind()`입니다.

```python
sidebar.width = bind(lambda w: w.parent.width // 3)
```

마크업에서는 지오메트리를 프로퍼티와 `anchors:`로 쓰며, 모두 바인딩됩니다.

## 그리기

[`render(surface)`](../../reference/navkit/widget.md#widgetrender)는 위젯을 그리지만 자식은 그리지 않습니다.
[`Surface`](../../reference/navkit/screen.md#surface)는 정확히 위젯만 덮으므로 `0, 0`부터 그리십시오. 바깥은 닿을 수
없습니다.

```python
from navkit.screen import DOUBLE_BOX


class Frame(Widget):
    parts = ("title",)

    def render(self, surface):
        surface.draw_box(0, 0, self.width, self.height, self.style, charset=DOUBLE_BOX, fill=" ")
        caption = " Files "
        surface.draw_text((self.width - len(caption)) // 2, 0, caption, self.part_style("title"))
```

- [`fill(x, y, w, h, char, style)`](../../reference/navkit/screen.md#surfacefill)은 사각형을 채웁니다.
- [`draw_text(x, y, text, style, max_width)`](../../reference/navkit/screen.md#surfacedraw_text)는 문자열 하나를
  그리고 사용한 셀 수를 반환합니다.
- [`draw_runs(x, y, runs, max_width)`](../../reference/navkit/screen.md#surfacedraw_runs)는 문자열 하나를 여러
  스타일로 그립니다. 스타일은 `(text, style)` 쌍으로 줍니다.
- [`draw_box(x, y, w, h, style, charset=, fill=)`](../../reference/navkit/screen.md#surfacedraw_box)는 테두리를
  그립니다.

**텍스트는 `draw_text`/`draw_runs`로 그리고, 절대 한 셀씩 그리지 마십시오.** 이 두 메서드는 히브리어와 아랍어,
전각 문자와 결합 문자를 배치하고, 오른쪽에서 왼쪽 화면에서는 좌우를 뒤집습니다. 강조된 글자가 있는 캡션은 `draw_runs`
호출 한 번입니다.

```python
surface.draw_runs(1, 0, [("~", normal), ("C", hot), ("opy", normal)])
```

색은 스타일시트에서 옵니다. 위젯 자체에는 `self.style`, 위젯이 그리는 이름 있는 파트에는
`self.part_style("row", selected=True)`를 씁니다([스타일시트](06-stylesheets.md) 참고).
[`render_after()`](../../reference/navkit/widget.md#widgetrender_after)는 자식 위에 그리며, 맨 위에 있어야 하는
장식에 씁니다.

## 트리

[`add(child)`](../../reference/navkit/widget.md#widgetadd)는 자식을 뒤에 덧붙이고 그 자식을 반환합니다. 마지막
자식이 맨 위에 있습니다. [`remove(child)`](../../reference/navkit/widget.md#widgetremove)는 자식과 그 아래의 모든
것을 떼어 냅니다. `parent`와 `children`은 이름 그대로입니다.

```python
window = desktop.add(Window())
desktop.raise_child(window)   # reorder; never remove and re-add to raise
desktop.remove(window)
```

자식에게 생성자에서 부모를 줄 수도 있습니다: `Label(parent=dialog)`.

## 생명 주기: `mounted()`와 `unmounting()`

위젯은 애플리케이션의 트리 안에 있는 동안 *마운트되어* 있습니다
([`is_mounted`](../../reference/navkit/widget.md#widgetis_mounted)).
[`mounted()`](../../reference/navkit/widget.md#widgetmounted)는 트리에 들어간 직후 호출되고(부모가 먼저),
[`unmounting()`](../../reference/navkit/widget.md#widgetunmounting)은 트리를 떠나기 직전에 호출됩니다(자식이 먼저).
둘 다 일반 동기 메서드입니다.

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

이펙트도 `mounted()`에서 만듭니다. `remove()`가 이펙트를 해제합니다([반응형 값](04-reactive.md) 참고).

## 포커스

키는 [`Application.focused`](../../reference/navkit/application.md#applicationfocused)로 갑니다. 키를 받으려는
위젯은 `can_focus = True`로 설정하고 [`focus()`](../../reference/navkit/widget.md#widgetfocus)로 키보드를
가져옵니다. [`focus_next()`](../../reference/navkit/app/focus.md#focusfocus_next)는 탭 순서(보이고 포커스를 받을
수 있는 위젯들의 트리 순서)를 따라 이동합니다.

키는 먼저 포커스를 가진 위젯으로 가고, 핸들러가 `True`를 반환할 때까지 그 조상들에게 차례로 갑니다. 포커스를 가진
위젯이 없으면 루트에만 갑니다.

```python
field = dialog.add(InputLine())
field.can_focus = True        # InputLine already does this
field.focus()                 # False if it cannot take focus now
assert field.focused          # computed; also the :focused state in a stylesheet
```

`can_focus`는 `__init__`이나 마크업에서 설정하고, 절대 일반 클래스 속성으로 두지 마십시오. 그러면 반응형 속성을
가려 버립니다.

## 키와 마우스

`on_key`는 [`KeyEvent`](../../reference/navkit/events.md#keyevent)를 받습니다. `name`은 키 전체(`"ctrl+shift+f6"`),
`matches()`는 키 사양과 비교하고, `char`는 입력된 텍스트, `is_printable`은 그것을 삽입할지 알려 줍니다.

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

`on_mouse_click`은 **위젯 자신의 좌표**로 된 [`MouseClickEvent`](../../reference/navkit/events.md#mouseclickevent)를
받습니다. 이동과 휠을 포함한 모든 마우스 보고가 오므로 `action`과 `button`을 확인하십시오. 더블 클릭은 누름 뒤에
`DoubleClickEvent`(`on_double_click`)로 오고, 붙여 넣기는 `PasteEvent`(`on_paste`)로 오며 키처럼 포커스 경로에
전달됩니다.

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

긴 `on_key`보다는 명령에 바인딩된 키가 더 나은 도구입니다.
[이벤트, 명령, 키](05-events-commands-keys.md)를 참고하십시오.

## 모달 위젯과 오버레이

[`Application.overlay(widget)`](../../reference/navkit/app/focus.md#focusoverlay)는 위젯을 루트의 마지막 자식으로,
즉 모든 것 위에 추가합니다. `modal = True`인 위젯은 마운트되어 있는 동안 모든 입력을 가져갑니다. 포커스는 그 안에
머물고, 바깥 클릭은 아무 데도 닿지 않으며, 애플리케이션 자체의 키 테이블은 물러납니다. 그 위젯을 제거하면 포커스가
되돌아갑니다.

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

대화 상자, 창, 메뉴는 이것 위에 만들어져 있습니다. navml의 `Dialog.execute()`는 자신을 오버레이하고 닫힐 때
응답합니다([대화 상자와 컨트롤](09-dialogs-and-controls.md)). 대화 상자의 지오메트리도 여기 팝업과 같은 이유로
바인딩해야 합니다.

## 커서

터미널의 커서는 포커스 경로에 있는 위젯이 요청한 곳에만 보입니다.
[`cursor_position()`](../../reference/navkit/widget.md#widgetcursor_position)은 위젯 자신의 좌표로 `(x, y)`를
반환하거나 `None`을 반환합니다. 커서의 모양은 [`caret`](../../reference/navkit/widget.md#widgetcaret) 스타일
프로퍼티입니다.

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
