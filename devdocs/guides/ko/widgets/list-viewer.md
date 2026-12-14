<!-- source: 5b7e60cc24ee -->
# ListViewer

커서가 있는 스크롤 목록으로, 자기 테두리 안에 들어 있습니다. Turbo Vision의 `TListViewer`입니다. 행을 스스로 그리므로 행은 어떤 값이든 될 수 있고 위젯이 되는 일은 없습니다. 목록이 행 수보다 길어지면 오른쪽 테두리에 스크롤 막대가 나타납니다. [TreeView](tree-view.md), [FileList](file-list.md), [HistoryList](history-list.md)가 이런 종류의 목록입니다.

![대화 상자 안의 색 구성표 목록, 커서는 "nord"에 있음](../../en/widgets/shots/list-viewer.svg)

## 마크업에서

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.list_viewer import ListViewer

#: Pick a colour scheme.
SchemeDialog(Dialog):
    modal_width: 36
    modal_height: 14
    title: "Colour scheme"

    Label:
        x: 2
        y: 2
        width: 20
        text: "~S~chemes"
        link: schemes

    ListViewer:
        id: schemes
        framed: False
        x: 3
        y: 3
        height: 6
        anchors:
            right: 3
        items: ["default", "dark", "norton", "nord", "gruvbox", "paper", "phosphor", "sepia"]
```

대화 상자 안에서는 DOS Navigator가 그랬듯이 목록에 자기 테두리를 붙이지 않습니다(`framed: False`). 대화 상자의 테두리로 충분하고, 스크롤 막대는 마지막 열을 차지합니다. `items`와 `cursor`는 초깃값만 주고 바인딩하지 않습니다. 커서는 목록이 스스로 옮기며, 목록은 그 자리에서 고치는 것이 아니라 교체해야 바뀐 것으로 칩니다(`schemes.items = [*schemes.items, "ember"]`).

## Python에서

<!-- shot: 42x16 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.list_viewer import ListViewer

SCHEMES = ["default", "dark", "norton", "nord", "gruvbox", "paper", "phosphor", "sepia"]


def example() -> Dialog:
    dialog = Dialog(title="Colour scheme", modal_width=36, modal_height=14)
    schemes = ListViewer(parent=dialog, x=3, y=3, width=30, height=6, framed=False, items=SCHEMES, cursor=3)
    Label(parent=dialog, x=2, y=2, width=20, text="~S~chemes", link=schemes)
    schemes.focus()
    return dialog
```

`selected`는 커서 아래의 항목(`schemes.selected == "nord"`)이며, 빈 목록에서는 `None`입니다.

행에 적히는 내용, 테두리의 캡션, Enter의 의미는 재정의할 메서드입니다.

```python
from typing import Any

from navml.widgets.dialog.list_viewer import ListViewer


class SchemeList(ListViewer):
    def row_text(self, index: int, item: Any) -> str:
        return f" {index + 1}. {item}"       # str(item) by default

    def title_text(self) -> str:
        return "Schemes"                     # written into the top frame

    def footer_text(self) -> str:
        return f"{len(self.items)} schemes"  # written into the bottom frame

    async def choose(self) -> bool:
        """Enter, or a double click on a row: close the dialog with it."""
        self.parent.close(self.selected)
        return True
```

## 프로퍼티

| 프로퍼티 | 기본값 | 설명 |
|---|---|---|
| `items` | `[]` | 나열하는 것. 초깃값만 주고 바인딩하지 않습니다. 바꾸려면 교체하십시오. |
| `cursor` | `0` | 커서가 있는 행. 초깃값만 주고 바인딩하지 않습니다. |
| `scroll` | `0` | 처음 보이는 행. 커서를 저절로 따라갑니다. |
| `header` | `0` | 위 테두리 아래에 열 제목용으로 남겨 두는 줄 수. |
| `framed` | `True` | 목록이 자기 테두리를 그릴지 여부. 끄면 스크롤 막대가 마지막 열을 차지합니다. |
| `tooltips` | `[]` | 항목마다 하나씩, 항목 순서대로의 툴팁. |
| `page_keys` | `True` | PgUp과 PgDn이 목록을 페이지 단위로 넘길지 여부. 끄면 그 키는 바깥으로(탭 뷰로) 넘어갑니다. |
| `error` | `None` | 행 대신 표시할 메시지. |

커서 행은 목록이 키보드를 가진 동안에만 보입니다.

## 키

| 키 | 동작 |
|---|---|
| Up, Down | 이전 또는 다음 행 |
| PgUp, PgDn | 한 페이지 위 또는 아래 |
| Home, End | 첫 행 또는 마지막 행 |
| Enter | `choose()`: 하위 클래스가 정하기 전에는 아무것도 하지 않습니다 |

클릭하면 커서가 옮겨지고, 단추를 누른 채 끌면 커서가 따라오며 가장자리를 넘으면 스크롤됩니다. 더블 클릭은 `choose()`이고, 휠은 세 행씩 스크롤합니다.

## 참고 항목

- [라이브러리 레퍼런스의 `ListViewer`](../../../reference/navml/widgets/dialog/list_viewer/list_viewer.md#listviewer)
- [TreeView](tree-view.md), [FileList](file-list.md), [HistoryList](history-list.md), [ScrollBar](scroll-bar.md)
- [대화 상자와 컨트롤](../09-dialogs-and-controls.md)
