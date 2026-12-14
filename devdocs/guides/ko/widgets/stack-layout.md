<!-- source: 420e7b47ef62 -->
# StackLayout

모든 자식을 영역 전체에 겹쳐 놓습니다. 자식의 순서가 쌓이는 순서이며, 첫 자식이 먼저 그려집니다. 자신은 아무것도 그리지 않습니다. 다른 층의 `visible`을 바인딩해서 한 번에 한 층만 보여 주십시오. 여기서는 라디오 단추가 스택이 보여 줄 목록을 고릅니다.

![목록 위에 라디오 단추 두 개가 있는 대화 상자. 스택은 첫 단추가 고른 목록을 보여 줍니다](../../en/widgets/shots/stack-layout.svg)

## 마크업에서

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.dialog.radio_buttons import RadioButtons
from navml.widgets.layout.stack_layout import StackLayout

#: One list or the other, in the same place.
ViewDialog(Dialog):
    modal_width: 40
    modal_height: 14
    title: "View"
    buttons: "ok"

    RadioButtons:
        id: view
        x: 2
        y: 2
        width: 36
        height: 1
        items: ["~F~olders", "F~i~les"]

    StackLayout:
        x: 2
        y: 4
        width: 36
        height: 5

        ListViewer:
            items: ["bin", "docs", "src"]
            visible: view.value == 0

        ListViewer:
            items: ["LICENSE", "Makefile", "README.md"]
            visible: view.value == 1
```

## Python에서

`bind`는 `visible: view.value == 0` 같은 마크업 줄이 컴파일된 결과입니다.

<!-- shot: 46x16 -->
```python
from navkit.reactive import bind
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.dialog.radio_buttons import RadioButtons
from navml.widgets.layout.stack_layout import StackLayout


def example() -> Dialog:
    dialog = Dialog(title="View", buttons="ok", modal_width=40, modal_height=14)
    view = RadioButtons(parent=dialog, x=2, y=2, width=36, height=1, items=["~F~olders", "F~i~les"])
    stack = StackLayout(parent=dialog, x=2, y=4, width=36, height=5)
    folders = ListViewer(parent=stack, items=["bin", "docs", "src"])
    files = ListViewer(parent=stack, items=["LICENSE", "Makefile", "README.md"])
    folders.visible = bind(lambda w: view.value == 0)
    files.visible = bind(lambda w: view.value == 1)
    return dialog
```

숨겨진 층은 그리기에서도 탭 순서에서도 빠지므로, 키보드는 보이는 층에만 닿습니다.

## 프로퍼티

이 레이아웃에는 자신의 프로퍼티가 없으며, 자식의 `basis`와 `grow` 힌트는 무시됩니다. 층에는 요청할 몫이 없습니다. 보이는 모든 자식은 레이아웃의 사각형 전체를 받습니다.

## 참고 항목

- [라이브러리 레퍼런스의 `StackLayout`](../../../reference/navml/widgets/layout/stack_layout/stack_layout.md#stacklayout)
- 탭 뒤에서 한 번에 한 페이지를 보여 주는 [TabView](tab-view.md)
- [DockLayout](dock-layout.md), [GridLayout](grid-layout.md), [HorizontalLayout](horizontal-layout.md)
- [반응형 값](../04-reactive.md)
