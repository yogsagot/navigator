<!-- source: 78e589ee2582 -->
# ProgressBar

작업이 진행될수록 차오르는 막대입니다. `total` 중 `value`만큼을 DOS Navigator의 게이지 문자로 그리며, 끝난 부분은 `█`, 나머지는 `▒`입니다. 길이는 막대를 배치하는 쪽이 정하며, 옆에 쓸 백분율이나 개수는 직접 씁니다.

![파일을 복사하는 대화 상자. 막대가 5분의 2만큼 차 있고 아래에 40%가 있습니다](../../en/widgets/shots/progress-bar.svg)

## 마크업에서

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.progress_bar import ProgressBar

#: How far a copy has got.
CopyProgress(Dialog):
    modal_width: 40
    modal_height: 8
    title: "Copying"
    buttons: "none"

    #: Bytes copied so far, and how many there are.
    property done: 0
    property size: 0

    StaticText:
        y: 2
        anchors:
            left: 2
            right: 2
        text: "readme.txt"

    ProgressBar:
        id: bar
        y: 4
        anchors:
            left: 2
            right: 2
        value: root.done
        total: root.size

    StaticText:
        y: 5
        anchors:
            left: 2
            right: 2
        align: "center"
        text: "%d%%" % bar.percent
```

`value`와 `total`을 작업량을 세는 것에 바인딩합니다. 둘 중 하나가 바뀌면 막대가 다시 그려집니다.

## Python에서

<!-- shot: 46x12 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.progress_bar import ProgressBar


def example() -> Dialog:
    dialog = Dialog(title="Copying", buttons="none", modal_width=40, modal_height=8)
    StaticText(parent=dialog, x=2, y=2, width=36, text="readme.txt")
    bar = ProgressBar(parent=dialog, x=2, y=4, width=36)
    bar.total = 2_000_000                     # its own values are assigned, not passed
    bar.value = 800_000                       # from the worker's progress, as it goes
    StaticText(parent=dialog, x=2, y=5, width=36, align="center", text=f"{bar.percent}%")
    return dialog
```

스레드에서 하는 작업은 일반 필드에 보고합니다. 그 값을 루프에서(타이머나 게시한 이벤트로) `value`에 옮기고, 스레드 자체에서는 절대 옮기지 마십시오.

## 프로퍼티

| 프로퍼티 | 기본값 | 설명 |
|---|---|---|
| `value` | `0` | 작업이 어디까지 진행되었는지. |
| `total` | `0` | 작업이 어디까지 가는지. `0` 이하는 내용이 없는 작업으로, 끝난 것으로 표시됩니다. |
| `fraction` | 계산된 값 | 끝난 비율, 0부터 1까지. |
| `percent` | 계산된 값 | 내림한 정수 백분율. 끝났을 때만 100입니다. |

| 스타일 프로퍼티 | 기본값 | 설명 |
|---|---|---|
| `chars` | `dos` | 문자: `dos`(`█▒`)나 `ascii`(`#.`). |
| `::done` 파트 | 위젯의 스타일 | 끝난 부분. 스타일시트가 나머지와 따로 색을 입힐 수 있습니다. |

높이는 기본으로 한 행입니다. 자신의 `tooltip`이 없으면, 마우스를 올려 두었을 때 얼마나, 전체 중 얼마만큼 끝났고 얼마가 남았는지를 정확히 보여 줍니다.

## 참고 항목

- [라이브러리 레퍼런스의 `ProgressBar`](../../../reference/navml/widgets/progress_bar/progress_bar.md#progressbar)
- 끝을 알 수 없는 작업에는 [Spinner](spinner.md)
- 스레드에서 보고하는 방법은 [이벤트 루프](../02-event-loop.md)
