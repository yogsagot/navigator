<!-- source: ab11515117ab -->
# CheckBoxes

서로 독립된 켜기/끄기 상자의 열로, Turbo Vision의 `TCheckBoxes`입니다. `value`는 항목 하나에 비트 하나인 숫자 하나이므로, 세 상자 중 첫째와 마지막이 선택되어 있으면 `0b101`로 읽힙니다. [Cluster](cluster.md)이며, 이 점은 [RadioButtons](radio-buttons.md)도 같습니다.

![대화 상자 안의 확인란 세 개: 첫째와 마지막은 선택되어 있고 가운데는 혼합 상태](../../en/widgets/shots/check-boxes.svg)

## 마크업에서

```nml
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog

#: How to copy.
CopyOptions(Dialog):
    modal_width: 40
    modal_height: 10
    title: "Copy"

    CheckBoxes:
        id: options
        x: 2
        y: 2
        height: 3
        anchors:
            right: 2
        items: ["Copy ~a~ccess rights", "Follow ~l~inks", "~V~erify the copy"]
        tooltips: ["Keep the files' modes and owners", "", "Read each file back after writing it"]
```

선택 상태는 Python에서 숫자로 미리 채웁니다: `dialog.options.value = 0b101`.

## Python에서

<!-- shot: 46x12 -->
```python
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog


def example() -> Dialog:
    dialog = Dialog(title="Copy", modal_width=40, modal_height=10)
    CheckBoxes(parent=dialog, x=2, y=2, width=36, height=3,
               items=["Copy ~a~ccess rights", "Follow ~l~inks", "~V~erify the copy"],
               value=0b101, mixed=0b010)
    return dialog
```

비트로도, 캡션으로도 다시 읽을 수 있습니다.

```python
from navml.widgets.dialog.check_boxes import CheckBoxes

options = CheckBoxes(items=["Copy ~a~ccess rights", "Follow ~l~inks"], value=0b01)
assert options.chosen(0) and not options.chosen(1)
assert options.checked == ("Copy access rights",)
```

`mixed`는 상자를 켜지도 꺼지지도 않은 `[?]`로 보여 줍니다. 서로 다른 값을 가진 여러 대상에 대한 대화 상자 하나에 쓰입니다. 그런 비트는 `value`에서는 꺼져 있습니다. 누르면 켜짐으로 바뀌며, `tristate`에 있는 비트는 다시 `[?]`로 돌아올 수 있습니다.

## 프로퍼티

| 프로퍼티 | 기본값 | 설명 |
|---|---|---|
| `items` | `[]` | 캡션들. 각각 `~A~` 문자를 가질 수 있습니다. |
| `value` | `0` | 선택된 상자들. 항목 *i*에 비트 *i*입니다. |
| `mixed` | `0` | `[?]`로 표시되는 상자들. |
| `tristate` | `0` | 누르면 다시 `[?]`로 돌아갈 수 있는 상자들. |
| `sel` | `0` | 키보드가 놓인 항목. 옮겨도 아무것도 선택되지 않습니다. |
| `enable_mask` | `-1` | 바꿀 수 있는 항목들, 하나에 비트 하나. 비트를 지우면 그 항목이 회색으로 표시됩니다. |
| `tooltips` | `[]` | 각 항목의 툴팁. `items`와 순서가 맞습니다. |
| `checked` | | `~` 표시를 뺀, 선택된 캡션들(읽기 전용). |

`height`에 들어가는 것보다 행이 많으면 다음 열로 이어집니다. 표시 모양은 애플리케이션의 `--marks`(`[X]`, `[■]`...)나 스타일 프로퍼티 `look`을 따릅니다.

## 키

| 키 | 동작 |
|---|---|
| Up, Down, Home, End | 항목 사이를 이동합니다 |
| Left, Right | 열이 여럿일 때 다음 열로 갑니다 |
| Space | 항목을 선택하거나 선택을 해제합니다 |
| Alt+letter, letter | 캡션에 그 문자가 표시된 항목을 선택하거나 선택을 해제합니다 |

클릭하면 포인터 아래의 항목이 선택됩니다.

## 참고 항목

- [라이브러리 레퍼런스의 `CheckBoxes`](../../../reference/navml/widgets/dialog/check_boxes/check_boxes.md#checkboxes)
- [RadioButtons](radio-buttons.md), [Cluster](cluster.md), [GroupBox](group-box.md)
- [대화 상자와 컨트롤](../09-dialogs-and-controls.md)
