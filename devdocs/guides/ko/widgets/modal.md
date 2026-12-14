<!-- source: a743ccc0260b -->
# Modal

화면 가운데에 고정된, 테두리가 있는 상자로, 닫힐 때까지 모든 입력을 붙잡습니다. 모든 [Dialog](dialog.md)가 가진 테두리, 제목, 닫기 아이콘이 있지만 단추와 응답은 없습니다. "잠시 기다리십시오"처럼 무언가를 보여 주고 코드가 내리는 상자에 쓰십시오. 무언가를 묻는 상자에는 `Dialog`를 쓰십시오.

![디렉터리를 읽는 중이라고 알리는 모달 상자](../../en/widgets/shots/modal.svg)

## 마크업에서

```nml
from navml.widgets.dialog.modal import Modal
from navml.widgets.dialog.static_text import StaticText

#: Shown while a long read runs; taken down by code.
WaitBox(Modal):
    modal_width: 40
    modal_height: 6
    title: "Please wait"
    closable: False

    StaticText:
        x: 2
        y: 2
        anchors:
            right: 2
        text: "Reading /usr/share..."
```

크기는 `modal_width`와 `modal_height`에 바인딩되고 상자는 가운데에 놓입니다. `width`와 `height`가 아니라 이 둘을 설정하십시오. 그렇지 않으면 상자가 표시될 때 화면 전체로 늘어납니다.

## Python에서

<!-- shot: 50x10 -->
```python
from navml.widgets.dialog.modal import Modal
from navml.widgets.dialog.static_text import StaticText


def example() -> Modal:
    box = Modal(title="Please wait", modal_width=40, modal_height=6, closable=False)
    StaticText(parent=box, x=2, y=2, width=36, text="Reading /usr/share...")
    return box
```

모달에는 `execute()`가 없습니다. 애플리케이션의 `overlay()`로 띄우고 `close()`로 내리십시오. 모달이 떠 있는 동안 그 바깥의 키와 클릭은 어디에도 닿지 않으며, 닫히면 포커스가 원래 있던 곳으로 돌아갑니다.

```python
from navkit.widget import Widget
from navml.widgets.dialog.modal import Modal


class Reader(Widget):
    async def on_read(self, event) -> bool:
        self.wait = self.application.overlay(Modal(title="Please wait", modal_width=40, modal_height=6))
        self.spawn(self._read())
        return True

    async def _read(self) -> None:
        ...                      # the long work, on a thread
        self.wait.close()        # take the box down
```

## 프로퍼티

| 프로퍼티 | 기본값 | 설명 |
|---|---|---|
| `title` | `""` | 위쪽 테두리 가운데에, 양쪽에 공백 하나씩을 두고 표시됩니다. |
| `modal_width`, `modal_height` | `50`, `10` | 요청하는 크기입니다. 상자는 가운데에 놓입니다. |
| `closable` | `True` | `[■]` 모서리를 그리고 그것을 클릭하면 상자를 닫는지 여부입니다. |
| `first_focus` | `None` | 키보드가 처음 가는 컨트롤입니다. 없으면 탭 순서의 첫 컨트롤입니다. |
| `help_topic` | `""` | 키보드가 이 안에 있는 동안 F1이 보여 주는 것입니다. |

스타일 프로퍼티는 `border`(기본값 `double`)와 파트 `::title`, `::icon`입니다. 모달은 그림자를 드리웁니다.

## 키

| 키 | 동작 |
|---|---|
| Alt+letter | 캡션에서 그 글자를 `~`로 표시한 컨트롤을 활성화합니다 |

Tab과 Esc는 [Dialog](dialog.md)의 것입니다. 맨 모달은 이것들을 컨트롤에 맡깁니다.

## 참고 항목

- [라이브러리 레퍼런스의 `Modal`](../../../reference/navml/widgets/dialog/modal/modal.md#modal)
- [Dialog](dialog.md), [Window](window.md)
- [대화 상자와 컨트롤](../09-dialogs-and-controls.md)
