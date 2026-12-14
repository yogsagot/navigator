<!-- source: f217fd9d443a -->
# WindowStrip

[Desktop](desktop.md)의 창들을 번호순으로 한 줄에 늘어놓고 맨 위의 창을 표시합니다. 하나를 클릭하면 그 창이 앞으로 오고, 휠로 창들을 차례로 넘깁니다. Navigator는 이것을 메뉴 막대의 오른쪽 끝에 둡니다. 창이 둘보다 적으면 아무것도 그리지 않습니다. 창 하나는 가려질 일이 없기 때문입니다.

![세 창 위의 메뉴 막대와, 그 오른쪽 끝의 창 띠](../../en/widgets/shots/window-strip.svg)

## 마크업에서

```nml
from navml.widgets.desktop import Desktop
from navml.widgets.menu.menu_bar import MenuBar
from navml.widgets.window_strip import WindowStrip

#: A menu bar over a desktop, the windows listed at the bar's right end.
Screen:
    Desktop:
        id: desktop
        y: 1
        anchors:
            left: 0
            right: 0
            bottom: 0

    MenuBar:
        id: menu
        y: 0
        height: 1
        anchors:
            left: 0
            right: 0

    WindowStrip:
        desktop: desktop
        labels: True
        align: "right"
        y: 0
        height: 1
        anchors:
            left: 10
            right: 1
```

띠는 막대 위에 그려지도록 막대 뒤에 옵니다.

## Python에서

<!-- shot: 60x12 -->
```python
from navkit.widget import Widget
from navml.widgets import Desktop, Window
from navml.widgets.menu.menu_bar import MenuBar
from navml.widgets.window_strip import WindowStrip


def example() -> Widget:
    screen = Widget()
    desktop = Desktop(parent=screen)
    desktop.pin_rect(0, 1, 60, 11)
    for k, title in enumerate(("Notes", "Log", "Bookmarks")):
        desktop.open(Window(title=title, x=2 + 6 * k, y=1 + 2 * k, width=30, height=6))
    bar = MenuBar(parent=screen)
    bar.pin_rect(0, 0, 60, 1)
    bar.add_submenu("~F~ile")
    # Bound, not assigned: a plain parent lays an assigned rectangle out to its own size.
    strip = WindowStrip(parent=screen)
    strip.pin_rect(10, 0, 49, 1)
    strip.desktop = desktop
    strip.labels = True
    strip.align = "right"
    return screen
```

## 프로퍼티

| 프로퍼티 | 기본값 | 설명 |
|---|---|---|
| `desktop` | `None` | 창들을 나열할 데스크톱. |
| `labels` | `False` | 칩이 번호 뒤에 창의 `short_name()`을 담는지 여부. |
| `align` | `"left"` | 칩들이 너비의 어느 끝에 붙는지: `"left"`나 `"right"`. |

너비에 비해 너무 긴 이름은 고르게 잘리며, 번호만 남을 때까지 줄어듭니다. 그래도 들어가지 않는 것은 끝에 `+3`처럼 개수로 표시됩니다. 칩의 툴팁은 그 창의 전체 이름과 창을 앞으로 가져오는 키입니다.

스타일시트용 파트는 `WindowStrip::chip`과 `WindowStrip::number`이며, 각각 맨 위의 창을 위한 `:selected`가 있습니다.

## 이벤트와 키

키는 받지 않습니다. 칩을 클릭하면 그 창이 활성화되고, 띠 위에서 휠을 돌리면 다음 번호나 이전 번호의 창이 앞으로 오며, 마지막에서 처음으로 순환합니다.

## 참고 항목

- [라이브러리 레퍼런스의 `WindowStrip`](../../../reference/navml/widgets/window_strip/window_strip.md#windowstrip)
- [Desktop](desktop.md), [Window](window.md), [WindowList](window-list.md)
- [창과 메뉴](../10-windows-and-menus.md)
