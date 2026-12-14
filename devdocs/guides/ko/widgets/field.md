<!-- source: 42c4982f6bf9 -->
# Field

캡션과 그것이 가리키는 줄이 나란히 놓이고, 앞서 입력한 줄들을 펼치는 `▐↓▌` 단추가 선택적으로 붙습니다.
[Label](label.md), [InputLine](input-line.md), [History](history-list.md) 단추가 한 행에 있는 것입니다. 대부분의 대화
상자가 텍스트 한 줄을 물을 때 이것을 씁니다.

![대화 상자 안의 필드 두 개, 첫 번째에 기록 단추가 있음](../../en/widgets/shots/field.svg)

## 마크업에서

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field

#: Connect to a server.
ConnectDialog(Dialog):
    modal_width: 50
    modal_height: 11
    title: "Connect"

    Field:
        id: host
        y: 2
        anchors:
            left: 2
            right: 2
        label_text: "~H~ost"
        label_width: 8
        history_id: "connect_host"

    Field:
        id: user
        y: 4
        anchors:
            left: 2
            right: 2
        label_text: "~U~ser"
        label_width: 8
```

필드는 한 행 높이이므로 `height: 1`을 쓰지 마십시오. 같은 `history_id`를 가진 필드들에 입력한 줄은 그 모든 필드에서
제안됩니다. OK는 줄을 기록하고, Cancel은 기록하지 않습니다.

## Python에서

<!-- shot: 56x13 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field


def example() -> Dialog:
    dialog = Dialog(title="Connect", modal_width=50, modal_height=11)
    host = Field(parent=dialog, x=2, y=2, width=46, label_text="~H~ost", label_width=8,
                 history_id="connect_host")
    host.value = "example.org"
    user = Field(parent=dialog, x=2, y=4, width=46, label_text="~U~ser", label_width=8)
    user.choices = ["root", "juris"]          # a fixed list instead of a history
    return dialog
```

`value`는 안쪽 줄(`field.entry.value`)에 양방향으로 닿습니다. `accept()`에서 읽으십시오.

## 프로퍼티

| 프로퍼티 | 기본값 | 설명 |
|---|---|---|
| `value` | `""` | 줄의 텍스트(`entry.value`의 별칭). |
| `label_text` | `""` | 캡션. `~A~` 구간이 하나 있습니다. |
| `label_width` | `12` | 줄이 시작되기 전에 캡션이 차지하는 열 수. |
| `history_id` | `""` | 줄이 기억해 두는 기록. 이름을 주면 세 열을 차지하는 `▐↓▌` 단추가 나타납니다. |
| `choices` | `[]` | 기록 대신 단추가 펼치는 고정 목록. |
| `key` | `""` | 필드가 편집하는 대상의 이름. 필드에 값을 넣고 거두어들이는 페이지가 씁니다. |

부분에는 id가 있습니다. `caption`(`Label`), `entry`(`InputLine`), `history`(단추)입니다.

## 키

| 키 | 동작 |
|---|---|
| Alt+letter | 키보드를 줄로 옮깁니다. 글자는 캡션에 표시된 글자입니다 |
| Down | 기록이나 선택지를 펼칩니다 |

그 밖의 모든 키는 [InputLine](input-line.md)의 것입니다.

## 참고 항목

- [라이브러리 레퍼런스의 `Field`](../../../reference/navml/widgets/dialog/field/field.md#field)
- [InputLine](input-line.md), [Label](label.md), [HistoryList](history-list.md), [MaskedField](masked-field.md)
- [대화 상자와 컨트롤](../09-dialogs-and-controls.md)
