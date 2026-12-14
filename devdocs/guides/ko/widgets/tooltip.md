<!-- source: 9c2100ae9b4a -->
# Tooltip

위젯의 `tooltip`이 표시되는 상자입니다. 툴팁이 있는 위젯 위에 마우스가 머물면 navkit이 포인터 옆에 상자를 띄우고, 다음 입력이 오면 치웁니다. Shift+F11은 키보드가 있는 곳의 툴팁을 보여 줍니다. 머무는 포인터를 알리지 않는 터미널과 마우스에 손을 뻗지 않는 사람을 위한 것입니다. 텍스트는 여러분이 주고, 상자는 애플리케이션이 만듭니다.

![두 번째 확인란에 포커스가 있고 그 아래에 툴팁이 표시된 대화 상자](../../en/widgets/shots/tooltip.svg)

## 마크업에서

`tooltip`은 모든 위젯의 프로퍼티이므로, 위젯을 선언하는 곳 어디서나 한 줄이면 됩니다.

```nml
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog

#: Copy's options, each explained by a tooltip.
CopyOptions(Dialog):
    modal_width: 40
    modal_height: 9
    title: "Copy"
    buttons: "ok"

    CheckBoxes:
        x: 3
        y: 2
        width: 34
        height: 2
        items: ["~K~eep dates", "Copy ~a~ccess rights"]
        tooltips: ["The copy gets the original's times", "Owner, group and mode as the original's"]
        tooltip: "How the copies are made"
```

클러스터는 항목마다 툴팁을 하나씩 받습니다(`tooltips`). 툴팁이 없는 항목은 클러스터 자신의 `tooltip`을 보여 줍니다. 툴팁이 없는 위젯은 툴팁이 있는 가장 가까운 조상의 것을 보여 줍니다.

## Python에서

<!-- shot: 60x11 -->
```python
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog


def example() -> Dialog:
    dialog = Dialog(title="Copy", buttons="ok", modal_width=40, modal_height=9)
    options = CheckBoxes(parent=dialog, x=3, y=2, width=34, height=2,
                         items=["~K~eep dates", "Copy ~a~ccess rights"])
    options.tooltips = ["The copy gets the original's times", "Owner, group and mode as the original's"]
    options.tooltip = "How the copies are made"
    return dialog
```

그림은 두 번째 확인란에서 Shift+F11을 누른 모습입니다. `app.show_focus_tooltip()`이 코드에서 같은 일을 합니다. 여러 가지를 그리는 위젯은 `tooltip_at(x, y)`를 오버라이드해서 위치에 따라 답하고, `tooltip_anchor()`로 그중 키보드가 어디에 있는지 알려 줍니다.

```python
from navkit.widget import Widget


class Ruler(Widget):
    def tooltip_at(self, x: int, y: int) -> str:
        return f"Column {x + 1}"

    def tooltip_anchor(self) -> tuple[int, int]:
        return (0, 0)
```

## 툴팁 안의 키

일반 문자열은 물결표까지 그대로 표시되므로 경로를 이스케이프할 필요가 없습니다. 키를 툴팁의 `key` 색으로 구별하려면 텍스트를 `with_keys`로 만드십시오. 그러면 `Markup`이 됩니다.

```python
from navkit.tooltip import lines, plain, with_keys

text = with_keys("Close the window", "Ctrl-F4")
assert plain(text) == "Close the window (Ctrl-F4)"
both = lines(text, "Nothing to close")      # a line each
assert plain(both) == "Close the window (Ctrl-F4)\nNothing to close"
```

## 프로퍼티

| 모든 위젯에서 | 설명 |
|---|---|
| `tooltip` | 마우스가 위에 머물 때 보여 주는 것. 없으면 `""`입니다. |
| `tooltip_passes` | 자신의 툴팁이 없을 때 조상이 대신 답하게 할지 여부. 목록의 스크롤 막대에서는 `False`입니다. |
| `tooltip_at(x, y)` | 자신의 좌표로 된 한 점의 툴팁. 오버라이드하지 않으면 `tooltip`입니다. |
| `tooltip_anchor()` | Shift+F11을 위해, 그 안에서 키보드가 있는 곳: 캐럿, 없으면 모서리. |

| 애플리케이션에서 | 설명 |
|---|---|
| `tooltip_delay` | 상자가 나타나기 전에 포인터가 머물러야 하는 밀리초. |
| `show_focus_tooltip()` | 키보드가 있는 곳의 툴팁을 지금 보여 줍니다. 없으면 `False`입니다. |

`Tooltip` 위젯 자체는 `text`(`\n`마다 한 줄)와, 포인터의 셀인 `anchor`를 가집니다. 상자는 앵커의 한 셀 아래 오른쪽에 놓이며, 가장자리를 넘을 때는 앵커의 왼쪽이나 위에 놓이고, 화면보다 넓은 줄은 줄바꿈합니다. `::key` 파트가 `Markup`에 이름이 나온 키에 색을 입힙니다.

## 참고 항목

- [라이브러리 레퍼런스의 `Tooltip`](../../../reference/navkit/tooltip.md#tooltip)
- 저절로 사라지는 상자 [Toast](toast.md)
- `tooltip`이 선언된 곳 [Widget](widget.md)
