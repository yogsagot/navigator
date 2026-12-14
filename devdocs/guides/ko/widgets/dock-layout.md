<!-- source: c47ab470ac06 -->
# DockLayout

자식들을 가장자리에 붙이고(도킹하고), 가운데에 남은 곳을 채웁니다. 각 자식은 `dock` 스타일 힌트로 어디에 붙을지,
`basis`로 얼마나 두꺼울지 정합니다. 레이아웃 자체는 아무것도 그리지 않습니다. 여기서는 대화 상자 안에서 목록 둘과 텍스트
두 줄을 담고 있습니다.

![위에 한 줄, 아래에 한 줄이 붙고, 왼쪽에 목록 하나, 나머지를 채우는 목록 하나가 있는 대화 상자](../../en/widgets/shots/dock-layout.svg)

## 마크업에서

힌트는 자식의 `style:` 블록에 씁니다. 가장자리 자식들은 나오는 순서대로 남은 영역에서 자기 띠를 잘라 가지므로, 첫 `top`이
가장 위에 오고, 그 뒤의 `left`는 그 아래에서 시작합니다.

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.layout.dock_layout import DockLayout

#: A browser: folders on the left, their files filling the rest.
BrowseDialog(Dialog):
    modal_width: 50
    modal_height: 15
    title: "Browse"
    buttons: "ok"

    DockLayout:
        x: 2
        y: 2
        width: 46
        height: 8

        StaticText:
            text: "/home/user"
            style:
                dock: top
                basis: 1

        StaticText:
            text: "3 folders, 4 files"
            style:
                dock: bottom
                basis: 1

        ListViewer:
            id: folders
            items: ["bin", "docs", "src"]
            style:
                dock: left
                basis: 14

        ListViewer:
            id: files
            items: ["LICENSE", "Makefile", "README.md", "setup.cfg"]
```

## Python에서

같은 힌트를 `merge_style`로, 매핑이나 선언 문자열로 줍니다.

<!-- shot: 56x17 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.layout.dock_layout import DockLayout


def example() -> Dialog:
    dialog = Dialog(title="Browse", buttons="ok", modal_width=50, modal_height=15)
    dock = DockLayout(parent=dialog, x=2, y=2, width=46, height=8)
    path = StaticText(parent=dock, text="/home/user")
    path.merge_style({"dock": "top", "basis": 1})
    count = StaticText(parent=dock, text="3 folders, 4 files")
    count.merge_style("dock: bottom; basis: 1")
    folders = ListViewer(parent=dock, items=["bin", "docs", "src"])
    folders.merge_style({"dock": "left", "basis": 14})
    ListViewer(parent=dock, items=["LICENSE", "Makefile", "README.md", "setup.cfg"])  # fills the rest
    return dialog
```

## 각 자식에서 읽는 힌트

| 힌트 | 기본값 | 설명 |
|---|---|---|
| `dock` | `fill` | `top`, `bottom`, `left`, `right`, `fill` 또는 `none`. |
| `basis` | `0` | 가장자리 쪽으로 잰 자식의 두께: `top`과 `bottom`에서는 행 수, `left`와 `right`에서는 열 수. |

- 모든 `fill` 자식은 **같은** 남은 사각형을 받으므로, 여럿이면 층이 되어 나중 것이 앞의 것 위에 그려집니다. 자식들 사이에서
  어디에 나오든, 이들은 모든 가장자리 자식 다음에 배치됩니다.
- `none`은 자식의 지오메트리를 건드리지 않습니다. 나머지 위에 떠 있는 것에 씁니다.
- 숨겨진 자식은 띠를 받지 않으며, 다른 자식들이 그 자리를 차지합니다.

레이아웃 자체에는 프로퍼티가 없습니다.

## 참고 항목

- [라이브러리 레퍼런스의 `DockLayout`](../../../reference/navml/widgets/layout/dock_layout/dock_layout.md#docklayout)
- [StackLayout](stack-layout.md), [HorizontalLayout](horizontal-layout.md), [VerticalLayout](vertical-layout.md),
  [GridLayout](grid-layout.md)
- [대화 상자와 컨트롤](../09-dialogs-and-controls.md#레이아웃)
