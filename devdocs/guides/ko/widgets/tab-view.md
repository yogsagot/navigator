<!-- source: 3fe14bd186e9 -->
# TabView

탭 줄 뒤에 있는 페이지들로, 한 번에 한 페이지만 보입니다. 여러 묶음의 설정을 담는 대화 상자에 씁니다. 자식 하나하나가 페이지이며, 그 탭의 캡션은 페이지의 `title`입니다. `TabPage`는 그 이상은 아무것도 아닌 페이지로, 제목이 있는 컨테이너이며 그 안의 컨트롤은 대화 상자의 id를 유지합니다.

![탭이 세 개 있고 General 페이지가 보이는 대화 상자](../../en/widgets/shots/tab-view.svg)

## 마크업에서

```nml
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field
from navml.widgets.dialog.tab_page import TabPage
from navml.widgets.dialog.tab_view import TabView

#: Options, a page to a group.
OptionsDialog(Dialog):
    modal_width: 50
    modal_height: 13
    title: "Options"

    TabView:
        id: tabs
        y: 1
        height: 8
        anchors:
            left: 0
            right: 0
        tooltips: ["How it starts", "What it shows", "Where files go"]

        TabPage:
            id: general
            title: "General"

            CheckBoxes:
                id: startup
                x: 2
                y: 2
                height: 2
                anchors:
                    right: 2
                items: ["~R~estore the desktop", "~S~how the clock"]

        TabPage:
            id: display
            title: "Display"

        TabPage:
            id: paths
            title: "Paths"

            Field:
                id: temp
                x: 2
                y: 2
                anchors:
                    right: 2
                label_text: "~T~emporary"
                label_width: 11
```

페이지의 첫 행은 탭의 기준선입니다. 첫 행이 테두리인 대화 상자에서처럼 컨트롤은 `y: 1` 이하부터 배치하십시오. 모든 id는 어느 페이지에 있든 대화 상자의 것입니다(`dialog.temp.value`).

## Python에서

<!-- shot: 56x16 -->
```python
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.tab_page import TabPage
from navml.widgets.dialog.tab_view import TabView


def example() -> Dialog:
    dialog = Dialog(title="Options", modal_width=50, modal_height=13)
    tabs = TabView(parent=dialog, x=0, y=1, width=50, height=8)
    general = TabPage(parent=tabs, title="General")
    CheckBoxes(parent=general, x=2, y=2, width=44, height=2,
               items=["~R~estore the desktop", "~S~how the clock"], value=0b10)
    TabPage(parent=tabs, title="Display")
    TabPage(parent=tabs, title="Paths")
    return dialog
```

어떤 위젯이든 페이지가 될 수 있습니다. `title` 프로퍼티가 있는 자체 컴포넌트도 `TabPage`처럼 잘 동작합니다. 페이지는 `current`에 대입하지 말고 `tabs.select(index)`로 바꾸십시오. `select`는 다른 페이지를 숨기고 키보드도 옮깁니다.

## 프로퍼티

| 프로퍼티 | 기본값 | 설명 |
|---|---|---|
| `current` | `0` | 보이는 페이지의 인덱스. `select()`로 바꾸십시오. |
| `side` | `"top"` | `top`: 페이지 위에 상자 모양의 탭, `left`: 페이지 옆에 탭의 열, `simple`: 가로줄 위에 캡션만. |
| `tooltips` | `[]` | 각 탭의 툴팁으로, 페이지와 순서를 맞춥니다. |
| `joins_frame` | `False` | 탭 줄의 양 끝이 부모의 테두리 위에 놓여 T자로 만나는지 여부. |
| `TabPage.title` | `""` | 페이지 탭의 캡션. |

스타일 프로퍼티: 탭과 기준선의 `border`(`single`). 파트는 `::tab`, `::selected`, `::arrow`, `::current`입니다.

| 메서드 | 동작 |
|---|---|
| `select(index)` | 페이지 *index*만 보여 주고 키보드를 그 페이지에 줍니다 |
| `pages` | 탭 순서대로의 페이지들 |
| `page_of(widget)` | 위젯이 있는 페이지 |

## 키

| 키 | 동작 |
|---|---|
| Ctrl+PgDn, Ctrl+PgUp | 페이지 어디서든 다음 또는 이전 페이지(Ctrl+Tab, Ctrl+Shift+Tab도 같음) |
| PgDn, PgUp | 키보드를 가진 컨트롤이 받지 않으면 위와 같음 |
| Left, Right, Home, End | 키보드가 탭 줄에 있을 때: 다른 탭 |
| Tab | 탭 줄에서 페이지 안으로, 그 페이지에서 키보드가 마지막에 있던 곳으로 |

탭 줄은 대화 상자의 Tab 순서에서 단추들 다음, 맨 마지막입니다. 탭을 클릭하면 그 탭이 선택됩니다. 다 들어가지 않는 탭은 `←`와 `→` 사이에서 스크롤됩니다.

## 참고 항목

- [라이브러리 레퍼런스의 `TabView`](../../../reference/navml/widgets/dialog/tab_view/tab_view.md#tabview)
- [라이브러리 레퍼런스의 `TabPage`](../../../reference/navml/widgets/dialog/tab_page/tab_page.md#tabpage)
- [TabStrip](tab-strip.md), [Dialog](dialog.md), [StackLayout](stack-layout.md)
