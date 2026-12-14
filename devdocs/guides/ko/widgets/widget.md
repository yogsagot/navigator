<!-- source: c7cb46934b2d -->
# Widget

화면에 있는 모든 것의 바탕인 navkit의 기반 클래스입니다. 부모 안의 사각형으로, 자식들과 스타일시트에서 온 스타일, 그리고 자신을 그리는 `render`를 가집니다. 직접 만드는 위젯은 상태를 `reactive` 필드로 선언하고 그것을 그리는 하위 클래스이며, 그 필드를 바꾸는 것은 무엇이든 위젯을 다시 그립니다.

![직접 만든 위젯이 그린 레벨 미터 세 개: CPU, Memory, Disk](../../en/widgets/shots/widget.svg)

## 마크업에서

루트에 기반 클래스가 없는 문서(`Name:`)는 `Widget`에서 파생됩니다. 마크업은 다른 위젯들로 위젯을 짜 맞춥니다. 스스로 그리는 위젯은 직접 작성한 절반의 `render`에서 그립니다.

```nml
from navml.widgets.dialog.static_text import StaticText

#: A status line: a message on the left, the time on the right.
StatusLine:
    class default_height: 1

    #: What it says.
    property message: ""
    #: The time, as it is shown.
    property clock: "12:00"

    style:
        fg: black
        bg: cyan

    StaticText:
        x: 1
        width: max(0, parent.width - 8)
        height: 1
        text: root.message

    StaticText:
        x: max(0, parent.width - 6)
        width: 5
        height: 1
        text: root.clock
```

## Python에서

<!-- shot: 32x3 -->
```python
from navkit.reactive import reactive
from navkit.screen import Surface
from navkit.widget import Widget


class Level(Widget):
    """A caption and how full something is, as a bar."""

    caption: str = reactive("")
    value: int = reactive(0)          # out of 100

    #: The filled part of the bar, for a sheet to colour apart.
    parts = ("bar",)
    #: One row, unless whoever places it says more.
    default_height = 1

    def render(self, surface: Surface) -> None:
        room = max(0, self.width - 14)
        filled = room * min(100, max(0, self.value)) // 100
        surface.fill(0, 0, self.width, self.height, " ", self.style)
        surface.draw_text(0, 0, self.caption, self.style, 8)
        surface.fill(8, 0, filled, 1, "█", self.part_style("bar"))
        surface.fill(8 + filled, 0, room - filled, 1, "·", self.style)
        surface.draw_text(self.width - 5, 0, f"{self.value:3d}%", self.style)


def example() -> Widget:
    board = Widget()
    for row, (caption, value) in enumerate((("CPU", 37), ("Memory", 64), ("Disk", 91))):
        level = Level(parent=board)
        level.caption, level.value = caption, value
        level.pin_rect(0, row, 32, 1)
    return board
```

일반 `Widget` 하위 클래스는 기반 클래스의 키워드 인수(지오메트리, `parent`, `inline_style`)만 받으며, 자신의 반응형 필드는 만든 뒤에 대입합니다. 마크업 컴포넌트와 [Control](control.md)은 자신의 것도 키워드 인수로 받습니다. 일반 `Widget`은 한 변이 바인딩되어 있지 않으면 자식들을 자기 크기에 맞춰 배치합니다. `pin_rect`는 네 변을 모두 바인딩합니다.

스타일시트는 새 클래스를 그 이름으로, 파트는 `::` 뒤에 써서 스타일링합니다.

```nss
Level            { fg: white; bg: blue }
Level::bar       { fg: yellow }
```

텍스트는 한 셀씩이 아니라 `draw_text`나 `draw_runs`로 그립니다. 그래야 히브리어와 아랍어가 올바른 순서로 나옵니다.

## 하위 클래스가 쓰는 것

| 이름 | 설명 |
|---|---|
| `x`, `y`, `width`, `height` | 부모 안에서의 위치. 유지하려면 바인딩합니다(`bind(lambda w: ...)`, `pin_rect`, `pin_edges`, `fill_parent`). |
| `visible` | 자신과 자식들이 그려지고 닿을 수 있는지 여부. |
| `can_focus` | 키보드를 받는지 여부. `focus()`가 키보드를 줍니다. |
| `tooltip` | 마우스가 위에 머물 때 보여 주는 것. 여러 가지를 그리는 위젯은 `tooltip_at(x, y)`. |
| `inline_style`, `merge_style()` | 스타일시트 위에 얹히는 자신의 선언. `style`은 둘에서 계산됩니다. |
| `parts`, `part_style(name, **states)` | 따로 모양을 갖고 그려지는 조각들과, 각각이 어떤 상태에서 어떻게 보이는지. |
| `default_height` | 높이가 주어지지 않았을 때의 높이. |
| `render(surface)` | 자신의 좌표로 자신을 그립니다. |
| `mounted()`, `unmounting()` | 살아 있는 트리에 들어갈 때와 나올 때. 이펙트와 타이머는 여기서 시작하고 멈춥니다. |
| `on_key`, `on_mouse_click`, `on_<event>` | 핸들러, 모두 `async`. `True`는 처리했다는 뜻입니다. |
| `keys` | 키 테이블, `{"ctrl+s": Save}`. |
| `add(child)`, `remove(child)` | 자식들. |
| `emit(event)` | 자신과 조상들에게 이벤트를 올려 보냅니다. |

## 참고 항목

- [라이브러리 레퍼런스의 `Widget`](../../../reference/navkit/widget.md#widget)
- 대화 상자가 포커스를 줄 수 있는 모든 것의 기반 [Control](control.md)
- [Python에서 위젯 다루기](../11-widgets-from-python.md)와 [스타일시트](../06-stylesheets.md)
