<!-- source: 9e5d10a7bc22 -->
# GroupBox

관련된 컨트롤들을 두르는, 제목이 붙은 단일선 테두리입니다. DOS Navigator의 *시스템 정보*가 상자를 그리던 방식으로, 윗줄에 레이블이 있는 Turbo Vision의 테두리 뷰입니다. 스스로는 키보드를 받지 않으며, 안에 있는 컨트롤들이 받습니다.

![확인란 두 개를 두른, Options라는 제목의 그룹 상자](../../en/widgets/shots/group-box.svg)

## 마크업에서

자식들은 상자 자신의 좌표로 배치됩니다. 테두리가 각 변의 바깥쪽 행과 열을 차지하므로 첫 빈 셀은 `x: 1`, `y: 1`입니다.

```nml
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.group_box import GroupBox

#: Choose how to search.
SearchDialog(Dialog):
    modal_width: 40
    modal_height: 10
    title: "Search"

    GroupBox:
        x: 2
        y: 2
        height: 4
        anchors:
            right: 2
        title: "~O~ptions"

        CheckBoxes:
            id: options
            x: 1
            y: 1
            height: 2
            anchors:
                right: 1
            items: ["~C~ase sensitive", "~W~hole words"]
```

## Python에서

<!-- shot: 44x12 -->
```python
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.group_box import GroupBox


def example() -> Dialog:
    dialog = Dialog(title="Search", modal_width=40, modal_height=10)
    box = GroupBox(parent=dialog, x=2, y=2, width=36, height=4, title="~O~ptions")
    CheckBoxes(parent=box, x=1, y=1, width=34, height=2, items=["~C~ase sensitive", "~W~hole words"])
    return dialog
```

## 프로퍼티

| 프로퍼티 | 기본값 | 설명 |
|---|---|---|
| `title` | `""` | 위쪽 변에 두 셀 들여서 양옆에 빈칸을 두고 놓이는 캡션. `~A~` 부분은 바로 가기 색으로 그려집니다. 비어 있으면 캡션이 없습니다. |

| 스타일 프로퍼티 | 기본값 | 설명 |
|---|---|---|
| `border` | `single` | 테두리 문자. 상자 문자 집합(`single`, `double`...) 중 하나입니다. |

파트는 `title`과 `shortcut`으로, 스타일시트가 캡션과 그 표시된 문자에 색을 입히는 데 씁니다.

## 참고 항목

- [라이브러리 레퍼런스의 `GroupBox`](../../../reference/navml/widgets/dialog/group_box/group_box.md#groupbox)
- [Dialog](dialog.md), [CheckBoxes](check-boxes.md), [RadioButtons](radio-buttons.md)
- [스타일시트](../06-stylesheets.md)
