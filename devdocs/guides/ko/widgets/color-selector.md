<!-- source: 54ae5f94b021 -->
# ColorSelector

PC의 열여섯 색을 4×4 격자로 보여 주고 그중 하나를 고르는 것입니다. Turbo Vision의 `TColorSelector`입니다. 짝인 `ColorDisplay`는 고르고 있는 색으로 텍스트 견본을 보여 줍니다. Navigator의 *옵션 > 색*은 이 둘로 만들어졌습니다.

![전경색 선택기와 배경색 선택기, 그리고 고른 색 조합으로 쓴 텍스트 견본](../../en/widgets/shots/color-selector.svg)

## 마크업에서

`color`는 속성 바이트 순서대로 놓인 열여섯 개의 이름인 `COLORS`에 대한 인덱스입니다. 두 선택기에 바인딩된 `ColorDisplay`는 선택기가 바뀔 때 따라 바뀝니다.

```nml
from navkit.style import Style
from navkit.stylesheet import COLOR_NAMES
from navml.widgets.dialog.color_selector import COLORS, ColorDisplay, ColorSelector
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label

#: Pick a pair of colours.
ColoursDialog(Dialog):
    modal_width: 36
    modal_height: 14
    title: "Colours"

    Label:
        x: 2
        y: 2
        width: 12
        text: "~F~oreground"
        link: fore

    ColorSelector:
        id: fore
        x: 2
        y: 3
        width: 12
        height: 4
        color: 14

    Label:
        x: 18
        y: 2
        width: 12
        text: "~B~ackground"
        link: back

    ColorSelector:
        id: back
        x: 18
        y: 3
        width: 12
        height: 4
        color: 1

    ColorDisplay:
        x: 2
        y: 8
        width: 28
        height: 1
        sample: Style(fg=COLOR_NAMES[COLORS[max(0, fore.color)]], bg=COLOR_NAMES[COLORS[max(0, back.color)]])
```

## Python에서

<!-- shot: 42x16 -->
```python
from navkit.reactive import bind
from navkit.style import Style
from navkit.stylesheet import COLOR_NAMES
from navml.widgets.dialog.color_selector import COLORS, ColorDisplay, ColorSelector
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label


def example() -> Dialog:
    dialog = Dialog(title="Colours", modal_width=36, modal_height=14)
    fore = ColorSelector(parent=dialog, x=2, y=3, width=12, height=4, color=COLORS.index("yellow"))
    back = ColorSelector(parent=dialog, x=18, y=3, width=12, height=4, color=COLORS.index("blue"))
    Label(parent=dialog, x=2, y=2, width=12, text="~F~oreground", link=fore)
    Label(parent=dialog, x=18, y=2, width=12, text="~B~ackground", link=back)
    sample = ColorDisplay(parent=dialog, x=2, y=8, width=28, height=1)
    sample.sample = bind(lambda _: Style(fg=COLOR_NAMES[COLORS[max(0, fore.color)]],
                                          bg=COLOR_NAMES[COLORS[max(0, back.color)]]))
    return dialog
```

선택기는 열두 열(세 칸짜리 셀 네 개) × 네 줄입니다. 키나 클릭이 하는 일은 `choose(index)`입니다. 호출하는 쪽이 가진 색이 열여섯 색 중 어느 것도 아니면 `color`는 `-1`이고, 그때는 어떤 셀도 표시되지 않습니다.

## 프로퍼티

| 위젯 | 프로퍼티 | 기본값 | 설명 |
|---|---|---|---|
| `ColorSelector` | `color` | `-1` | 고른 색의 `COLORS` 안 인덱스, 없으면 `-1`입니다. |
| `ColorDisplay` | `sample` | `Style()` | 견본을 그리는 스타일입니다. |
| `ColorDisplay` | `text` | `" Text "` | 보여 주는 텍스트로, 뷰 전체에 반복됩니다(번역됨). |

색은 이름으로 그려지므로 `blue`는 터미널이나 고정된 팔레트가 파랑으로 그리는 색입니다. `ColorDisplay`는 키보드를 받지 않습니다.

## 키

| 키 | 동작 |
|---|---|
| Left, Right | 이전 또는 다음 색으로, 끝에서는 처음으로 돌아갑니다 |
| Up, Down | 한 줄 위나 아래로. 가장자리를 넘으면 다음 열로 가므로 키를 누르고 있으면 모든 색을 거칩니다 |

클릭은 포인터 아래 셀을 고르고, 셀 위에 마우스를 올리면 색 이름을 보여 줍니다.

## 참고 항목

- [라이브러리 레퍼런스의 `ColorSelector`](../../../reference/navml/widgets/dialog/color_selector/color_selector.md#colorselector)
- [RadioButtons](radio-buttons.md), [Control](control.md)
- [스타일시트](../06-stylesheets.md)
