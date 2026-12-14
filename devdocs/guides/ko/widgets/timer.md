<!-- source: 2693d2f09389 -->
# Timer

`interval` 밀리초마다 `TimerEvent`를 발생시키는 보이지 않는 위젯으로, 그것을 담은 위젯이 `on_timer`로 처리합니다. 아무것도 그리지 않고 자리도 차지하지 않습니다. 트리에 넣으면 마운트되어 있는 동안 똑딱입니다.

![10초 뒤에 닫힌다고 알리는 대화 상자. 텍스트는 타이머가 갱신합니다](../../en/widgets/shots/timer.svg)

## 마크업에서

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.timer import Timer

#: Says it is closing, and counts down to it.
ClosingSoon(Dialog):
    modal_width: 36
    modal_height: 8
    title: "Update"
    buttons: "ok"

    #: Seconds before it goes.
    property left: 10

    StaticText:
        y: 2
        anchors:
            left: 2
            right: 2
        align: "center"
        text: "Closing in %d seconds" % root.left

    Timer:
        interval: 1000
        on_timer: root.left = max(0, root.left - 1)
```

타이머가 프로퍼티를 바꾸면 그것에 바인딩된 텍스트가 따라 바뀝니다. 마크업의 `on_timer:` 줄은 똑딱일 때마다 실행되는 문장입니다. 대신 메서드를 지정하려면 타이머에 `id`를 주고 직접 작성한 절반에 `on_<id>_timer`를 쓰십시오.

## Python에서

<!-- shot: 42x10 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.timer import Timer


class ClosingSoon(Dialog):
    def __init__(self, seconds: int = 10, **kwargs):
        super().__init__(title="Update", buttons="ok", modal_width=36, modal_height=8, **kwargs)
        self.left = seconds
        self.line = StaticText(parent=self, x=2, y=2, width=32, align="center")
        self.timer = Timer(parent=self)
        self.show()

    def show(self) -> None:
        self.line.text = f"Closing in {self.left} seconds"

    async def on_timer(self, event) -> bool:
        self.left = max(0, self.left - 1)
        self.show()
        return True


def example() -> ClosingSoon:
    return ClosingSoon()
```

`TimerEvent`는 다른 내보낸 이벤트처럼 타이머에서 바깥쪽으로 전달되므로, `on_timer`를 가진 가장 가까운 위젯이 받습니다. 처리했다고 알리려면 `True`를 돌려주십시오. 똑딱임은 이벤트 큐를 거쳐 전달되므로 핸들러는 키의 핸들러처럼 배치 안에서 실행되고, 바꾼 내용은 다음 프레임에 그려집니다.

## 프로퍼티

| 프로퍼티 | 기본값 | 설명 |
|---|---|---|
| `interval` | `1000` | 이벤트 사이의 밀리초입니다. `0` 이하이면 멈추고, 값을 바꾸면 처음부터 다시 셉니다. |

| 이벤트 | 핸들러 | 담는 것 |
|---|---|---|
| `TimerEvent` | `on_timer` | 없습니다. |

마운트되어 있는 동안에만 셉니다. 살아 있는 트리에 들어간 때부터, 또는 그 전에 마운트된 트리라면 애플리케이션이 시작할 때부터, 제거될 때까지입니다. 다시 넣으면 새로 세기 시작합니다. 시계는 애플리케이션의 `call_every`입니다. 위젯이 필요 없는 반복에는 그것을 직접 쓰십시오.

## 참고 항목

- [라이브러리 레퍼런스의 `Timer`](../../../reference/navml/widgets/timer/timer.md#timer)
- 같은 시계로 도는 [Spinner](spinner.md)
- 내보낸 이벤트가 전달되는 방식은 [이벤트, 명령, 키](../05-events-commands-keys.md)
