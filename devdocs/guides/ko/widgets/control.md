<!-- source: bb334b16b18d -->
# Control

대화 상자가 키보드를 넘겨줄 수 있는 모든 것의 기반으로, Turbo Vision의 포커스를 받는 뷰에 해당합니다. `Control`은 [Widget](widget.md)으로서 비활성화되어 있지 않으면 포커스를 받고, 자기 `~X~` 글자에 응답하며, 선언한 프로퍼티를 생성자 키워드 인수로 받습니다. 라이브러리에 없는 컨트롤이 필요하면 이것을 하위 클래스로 만드십시오.

![Control을 바탕으로 만든 수량 스테퍼와 OK 단추가 있는 대화 상자](../../en/widgets/shots/control.svg)

## 마크업에서

컨트롤의 마크업 절반은 그것이 담는 것을 선언합니다. 어떻게 그리고 키가 무엇을 하는지는 직접 작성한 절반(`stepper.nml` 옆의 `stepper.py`)이 맡습니다.

```nml
from navml.widgets.dialog.control import Control

#: A number changed with the arrows, between two bounds.
Stepper(Control):
    class default_height: 1

    #: The caption, with its ~letter~.
    property text: ""
    property value: 1
    property minimum: 0
    property maximum: 99
```

대화 상자에 놓으면 여느 컨트롤과 같습니다. `text: "~Q~uantity"`, `value: 3`을 준 `Stepper:`에서 대화 상자의 Tab 순서, 그 글자, `disabled`가 곧바로 동작합니다.

## Python에서

<!-- shot: 40x10 -->
```python
from navkit.events import KeyEvent
from navkit.reactive import reactive
from navkit.screen import Surface
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.control import Control
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import draw_caption


class Stepper(Control):
    """A number changed with the arrows, between two bounds."""

    text: str = reactive("")
    value: int = reactive(1)
    minimum: int = reactive(0)
    maximum: int = reactive(99)

    parts = ("shortcut", "value")
    default_height = 1

    def render(self, surface: Surface) -> None:
        surface.fill(0, 0, self.width, self.height, " ", self.style)
        used = draw_caption(surface, 0, 0, self.text, self.style, self.part_style("shortcut"))
        surface.draw_text(used + 1, 0, f" ◄ {self.value:>2} ► ", self.part_style("value"))

    async def on_key(self, event: KeyEvent) -> bool:
        if self.inert:
            return False
        if event.key in ("left", "-"):
            self.value = max(self.minimum, self.value - 1)
        elif event.key in ("right", "plus"):
            self.value = min(self.maximum, self.value + 1)
        else:
            return False
        return True


def example() -> Dialog:
    dialog = Dialog(title="Order", buttons="none", modal_width=34, modal_height=8)
    Stepper(parent=dialog, x=3, y=2, width=24, text="~Q~uantity", value=3, maximum=10)
    Button("~O~K", parent=dialog, x=11, y=4, width=10, height=2, default=True)
    return dialog
```

`Stepper(value=3)`가 동작하는 것은 `take_declared` 덕분입니다. 클래스가 선언하는 반응형 값은 모두 키워드 인수가 됩니다. 대화 상자의 첫 컨트롤이 키보드를 받으므로, 그림에서는 스테퍼에 포커스가 있습니다.

스타일시트는 클래스 이름, 파트, 상태로 이것의 스타일을 정합니다(테마 자체의 변수를 쓰면 대화 상자의 모양에 맞춰집니다).

```nss
Stepper                  { fg: $dialog-label-normal-fg; bg: $dialog-label-normal-bg }
Stepper::shortcut        { fg: $dialog-label-shortcut-fg }
Stepper::value           { fg: $dialog-input-normal-fg; bg: $dialog-input-normal-bg }
Stepper:focused::value   { fg: $dialog-input-selected-fg; bg: $dialog-input-selected-bg }
```

## Widget에 더하는 것

| 이름 | 설명 |
|---|---|
| `accepts_focus` | 클래스 속성: 활성화되어 있다면 키보드를 받을지 여부. [Label](label.md)에서는 `False`. |
| `disabled` | Tab 순서에서 빼고 회색으로 표시합니다. 이것이나 그 조상이 비활성화된 동안 `inert`가 참입니다. |
| `can_focus` | `accepts_focus and not inert`에 바인딩되어 있습니다. 읽기만 하고 대입하지 마십시오. |
| `key` | 이것이 편집하는 대상의 이름으로, 이 이름으로 컨트롤에 값을 채우고 거두는 페이지가 씁니다. |
| `shortcut` | 계산된 값: `text`의 `~글자~`를 소문자로, 없으면 `""`. |
| `shortcut_match(letter)` | 지금 그 글자가 이것에 닿는지 여부. |
| `activate(letter)` | 그 글자가 하는 일: 하위 클래스가 더 정하지 않으면 포커스를 옮깁니다(단추는 눌립니다). |
| `on_mouse_click` | 왼쪽 단추를 누르면 포커스를 옮기고, 아무것도 가로채지 않습니다. 재정의에서는 먼저 이것을 호출하십시오. |

`parse_shortcut("~O~K")`는 `("OK", 0, "o")`를 돌려줍니다. `shortcut_runs`와 `draw_caption`은 글자를 강조한 캡션을 한 번의 호출로 그립니다.

## 참고 항목

- [라이브러리 레퍼런스의 `Control`](../../../reference/navml/widgets/dialog/control/control.md#control)
- [Cluster](cluster.md): 확인란과 라디오 단추 뒤에 있는 컨트롤
- [Widget](widget.md), 그리고 [대화 상자와 컨트롤](../09-dialogs-and-controls.md)
