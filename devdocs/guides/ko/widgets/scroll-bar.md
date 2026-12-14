<!-- source: ced21dbcbf18 -->
# ScrollBar

양 끝에 화살표가 있고, 뷰가 자신보다 긴 내용의 어디에 있는지 보여 주는 썸이 있는 막대입니다. Turbo Vision의
`TScrollBar`에 해당합니다. 마우스를 위한 장치이며 키보드를 받지 않습니다. 키는 그 옆의 뷰가 가집니다.
[ListViewer](list-viewer.md)에는 이미 하나가 있으니, 이 페이지는 직접 만든 뷰를 위한 것입니다.

![대화 상자 안의 세로 스크롤 막대와 가로 스크롤 막대](../../en/widgets/shots/scroll-bar.svg)

## 마크업에서

**스크롤 막대는 스스로 움직이지 않고 이벤트를 내보냅니다.** 클릭, 끌기, 휠은 요청된 값을 담은 `ScrollEvent`를
발생시킵니다. 소유자가 결정하고, `value`를 설정해 막대(와 그 뷰)를 움직입니다.

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.scroll_bar import ScrollBar

#: A page of a long text, and the bar beside it.
PageDialog(Dialog):
    modal_width: 40
    modal_height: 12
    title: "Page"

    ScrollBar:
        id: bar
        y: 1
        width: 1
        height: 7
        anchors:
            right: 1
        maximum: 100
        page: 10
        on_scroll: bar.value = event.value
```

바인딩된 `value`(`value: parent.top`)가 흔한 형태입니다. 이때 핸들러는 대신 그것이 바인딩된 대상을 움직입니다.

## Python에서

<!-- shot: 44x14 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.scroll_bar import ScrollBar, ScrollEvent


def example() -> Dialog:
    dialog = Dialog(title="Page", modal_width=40, modal_height=12)
    down = ScrollBar(parent=dialog, x=37, y=1, width=1, height=7, maximum=100, value=40, page=10)
    ScrollBar(parent=dialog, x=2, y=5, width=30, height=1, orientation="horizontal", maximum=100, value=75, page=10)

    async def scrolled(event: ScrollEvent) -> bool:
        down.value = event.value      # the owner decides; the bar does not move itself
        return True

    down.on_scroll = scrolled
    return dialog
```

`await bar.scroll_to(value)`는 코드에서 같은 것을 요청합니다. 이벤트를 내보낼 뿐 아무것도 움직이지 않습니다.

## 프로퍼티

| 프로퍼티 | 기본값 | 설명 |
|---|---|---|
| `orientation` | `"vertical"` | `vertical` 또는 `horizontal`. |
| `value` | `0` | 뷰가 시작하는 위치, 0부터 `maximum`까지. |
| `maximum` | `0` | 가장 큰 `value`. 0이면 스크롤할 것이 없어, 트랙만 가득하고 썸은 없습니다. |
| `page` | `1` | 트랙을 클릭할 때 움직이는 거리이자, 썸이 그려지는 길이. |
| `step` | `1` | 화살표를 클릭할 때 움직이는 거리. |

| 스타일 프로퍼티 | 기본값 | 설명 |
|---|---|---|
| `chars` | 터미널의 것 | 화살표, 트랙, 썸을 그리는 문자. |

파트는 `arrow`와 `thumb`이며, 스타일시트가 트랙과 따로 색을 칠할 수 있습니다.

## 이벤트와 마우스

| 이벤트 | 담는 것 | 시점 |
|---|---|---|
| `ScrollEvent` (`on_scroll`) | `value`: 사용자가 가려고 요청한 위치 | 클릭, 썸 끌기, 휠 |

- 화살표를 누르면 `step`만큼, 트랙을 누르면 `page`만큼 움직이며, 누른 부분 위에서 누르고 있는 동안 반복됩니다.
- 썸을 누르면 끌 수 있습니다. 놓을 때까지 막대가 마우스를 잡습니다.
- 휠은 한 칸에 세 단계씩 움직입니다.

## 참고 항목

- [라이브러리 레퍼런스의 `ScrollBar`](../../../reference/navml/widgets/dialog/scroll_bar/scroll_bar.md#scrollbar)
- [ListViewer](list-viewer.md), [TreeView](tree-view.md)
- [이벤트, 명령, 키](../05-events-commands-keys.md)
