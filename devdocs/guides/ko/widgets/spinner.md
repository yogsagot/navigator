<!-- source: b45439e2b546 -->
# Spinner

작업이 진행되는 동안 도는 셀 하나입니다. 끝을 알 수 없는 작업을 위한 것으로, *Reading file*이라고 적힌 상자가 멈춘 프로그램처럼 보이지 않게 해 줍니다. 화면에 있는 동안 `interval` 밀리초마다 저절로 넘어갑니다.

![파일을 읽는 상자, 메시지 옆에서 스피너가 돌고 있음](../../en/widgets/shots/spinner.svg)

## 마크업에서

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.spinner import Spinner

#: Work of unknown length.
ReadingBox(Dialog):
    modal_width: 34
    modal_height: 5
    title: ""
    buttons: "none"

    Spinner:
        id: spinner
        x: 9
        y: 2
        width: 1
        height: 1

    StaticText:
        x: 11
        y: 2
        width: 20
        text: "Reading file"
```

## Python에서

<!-- shot: 40x10 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.spinner import Spinner


def example() -> Dialog:
    dialog = Dialog(title="", buttons="none", modal_width=34, modal_height=5)
    Spinner(parent=dialog, x=9, y=2, width=1, height=1)
    StaticText(parent=dialog, x=11, y=2, width=20, text="Reading file")
    return dialog
```

마운트되면 돌기 시작하고 제거되면 멈춥니다. 직접 시작하거나 멈출 것은 없습니다. 멈춰 세우려면 `interval`을 `0`으로 설정하고, 작업이 끝나면 숨기십시오(`visible`).

## 프로퍼티

| 프로퍼티 | 기본값 | 설명 |
|---|---|---|
| `interval` | `100` | 프레임 사이의 밀리초. `0` 이하이면 멈춰 섭니다. |
| `frame` | `0` | 보이는 프레임. 끝없이 커지며, 셀은 그 값을 문자 집합의 길이로 나눈 나머지를 보여 줍니다. |

| 스타일 프로퍼티 | 기본값 | 설명 |
|---|---|---|
| `frames` | `auto` | 돌아가며 보여 주는 문자: `auto`와 `dos`(`▌▀▐▄`), `braille`(`⠋⠙⠹…`) 또는 `ascii`. |

자기 값은 키워드 인수로 넘기지 않고 생성한 뒤에 대입합니다(`spinner.interval = 0`).

## 참고 항목

- [라이브러리 레퍼런스의 `Spinner`](../../../reference/navml/widgets/spinner/spinner.md#spinner)
- 길이를 아는 작업에는 [ProgressBar](progress-bar.md)
- 같은 시계로 동작하는 [Timer](timer.md)
