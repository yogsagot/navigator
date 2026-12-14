<!-- source: 712ab3f62a2c -->
# HistoryList

앞서 입력한 줄들의 목록으로, 입력줄 옆의 `▐↓▌` 단추가 입력줄 위에 펼칩니다. Turbo Vision의 `THistory`와
`THistoryWindow`에 해당합니다. 여러분이 배치하는 것은 단추인 `History`이고, 단추가 여는 것이 목록인 `HistoryList`입니다.
같은 `history_id`를 가리키는 단추는 모두 하나의 목록을 공유하며, 이 목록은 세션 사이에 데이터베이스에 보관됩니다.

![줄 위에 기록이 펼쳐진 "Find" 대화 상자, 커서가 두 번째 항목에 있음](../../en/widgets/shots/history-list.svg)

## 마크업에서

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.history import History
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label

#: Ask what to look for, offering what was looked for before.
FindDialog(Dialog):
    modal_width: 44
    modal_height: 12
    title: "Find"

    Label:
        x: 2
        y: 2
        width: 20
        text: "~T~ext to find"
        link: text

    InputLine:
        id: text
        x: 3
        y: 3
        anchors:
            right: 6

    History:
        link: text
        history_id: "find"
        y: 3
        width: 3
        anchors:
            right: 3
```

단추는 자기 줄 바로 뒤에 오고 `link`로 그 줄을 가리킵니다. [Field](field.md)는 캡션, 줄, 이 단추를 하나로 합친 것입니다.
필드에는 `history_id: "find"`만 쓰면 됩니다.

## Python에서

<!-- shot: 48x14 -->
```python
from navml.history import HISTORY
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.history import History
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label


def example() -> Dialog:
    for earlier in ("TODO", "def render", "class Widget", "import asyncio"):
        HISTORY.add("find", earlier)          # newest first: "import asyncio" on top
    dialog = Dialog(title="Find", modal_width=44, modal_height=12)
    text = InputLine(parent=dialog, x=3, y=3, width=35, value="on_key")
    Label(parent=dialog, x=2, y=2, width=20, text="~T~ext to find", link=text)
    History(parent=dialog, x=38, y=3, width=3, link=text, history_id="find")
    return dialog
```

`HISTORY`는 모든 단추가 쓰는 저장소입니다. `add(id, text)`는 줄을 맨 위에 넣고(목록은 최신 것부터 스무 개를 보관합니다),
`entries(id)`는 목록 하나를 다시 읽으며, `remove`와 `clear`는 잊습니다. 그림의 목록은 줄에서 Down을 누를 때처럼
`History.open()`이 펼친 것입니다. 이것은 먼저 줄 자신의 `on_key`를 기록했으므로, 목록은 두 번째 항목, 즉 그 이전 항목에서
열립니다.

입력한 것을 기억하려고 따로 할 일은 없습니다. 대화 상자를 수락하면 기록이 있는 모든 줄이 기록되고, 취소하면 아무것도
기록되지 않습니다. 직접 하려면 `button.record()`를 호출하십시오.

### 대신 고정 목록

`choices`를 받은 단추는 기록 대신 그것을 펼칩니다. 파일의 소유자로 지정할 수 있는 사용자들처럼 프로그램이 넘겨주는
목록입니다. 아무것도 기록하지 않고, 줄에 이미 있는 항목에서 열리며, 입력하면 목록을 검색합니다.

```python
from navml.widgets.dialog.history import History
from navml.widgets.dialog.input_line import InputLine

owner = InputLine(x=3, y=3, width=20, value="root")
users = History(x=23, y=3, width=3, link=owner, choices=["root", "daemon", "www-data", "nobody"])
```

## 프로퍼티

단추인 `History`:

| 프로퍼티 | 기본값 | 설명 |
|---|---|---|
| `link` | `None` | 텍스트를 기억하고 바꿔 넣을 [InputLine](input-line.md). |
| `history_id` | `""` | 어느 목록인지. 같은 id를 가리키는 모든 단추가 공유합니다. |
| `choices` | `[]` | 비어 있지 않으면 기록 대신 펼칠 고정 목록. |

`store`는 단추가 읽는 `HistoryStore`로, 프로그램이 다른 것을 넘겨주지 않으면 `HISTORY`입니다. 단추가 펼치는
`HistoryList`는 줄보다 양쪽으로 한 열씩 넓고 여덟 행 높이인 [ListViewer](list-viewer.md)이며, 대화 상자에 맞게
잘립니다.

## 이벤트와 키

| 키 | 동작 |
|---|---|
| 줄에서 Down, 또는 `▐↓▌` 클릭 | 줄을 기록하고 목록을 펼칩니다 |
| Enter, 더블 클릭 | 항목을 줄에 넣고 전체를 선택하므로, 입력하면 그것이 바뀝니다 |
| Esc | 목록을 닫습니다. 줄은 그대로입니다 |
| Del | 커서 아래의 항목을 잊습니다(기록에서만) |
| 입력 | `choices` 목록을 검색합니다: 그렇게 시작하는 첫 항목 |

## 참고 항목

- [라이브러리 레퍼런스의 `History`와 `HistoryList`](../../../reference/navml/widgets/dialog/history/history.md#history)
- [Field](field.md), [InputLine](input-line.md), [ListViewer](list-viewer.md)
- [데이터베이스](../12-database.md)
