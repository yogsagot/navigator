<!-- source: 54ae5f94b021 -->
# ColorSelector

Một lưới bốn nhân bốn gồm mười sáu màu của PC, với một màu được chọn: `TColorSelector` của Turbo Vision. Widget đi
cùng nó, `ColorDisplay`, hiển thị một mẫu văn bản bằng các màu đang được chọn. *Tùy chọn > Màu sắc* trong Navigator
được dựng từ chúng.

![Một bộ chọn màu chữ và một bộ chọn màu nền với mẫu văn bản bằng cặp màu đã chọn](../../en/widgets/shots/color-selector.svg)

## Trong markup

`color` là chỉ số trong `COLORS`, mười sáu tên màu theo thứ tự của byte thuộc tính. Một `ColorDisplay` được ràng
buộc với hai bộ chọn sẽ theo chúng khi chúng thay đổi:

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

## Trong Python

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

Một bộ chọn rộng mười hai cột (bốn ô, mỗi ô ba cột) và cao bốn hàng. `choose(index)` là việc mà một phím hay một cú
nhấp làm; `color` là `-1` khi thứ nơi gọi đang giữ không phải là một trong mười sáu màu, và khi đó không ô nào được
đánh dấu.

## Thuộc tính

| Widget | Thuộc tính | Mặc định | Ý nghĩa |
|---|---|---|---|
| `ColorSelector` | `color` | `-1` | Chỉ số của màu được chọn trong `COLORS`, hoặc `-1` nếu không có. |
| `ColorDisplay` | `sample` | `Style()` | Style dùng để vẽ mẫu. |
| `ColorDisplay` | `text` | `" Text "` | Nội dung hiển thị, lặp lại trên khắp vùng xem (được dịch). |

Các màu được vẽ theo tên, nên `blue` là bất cứ màu nào terminal, hoặc một bảng màu được cố định, vẽ cho màu xanh lam.
`ColorDisplay` không bao giờ nhận bàn phím.

## Phím

| Phím | Tác dụng |
|---|---|
| Left, Right | Màu trước hoặc màu sau, quay vòng |
| Up, Down | Lên hoặc xuống một hàng; ra khỏi mép thì sang cột kế tiếp, nên giữ phím sẽ đi qua mọi màu |

Cú nhấp chọn ô dưới con trỏ chuột; di chuột qua một ô sẽ hiện tên màu.

## Xem thêm

- [`ColorSelector` trong tài liệu tham khảo thư viện](../../../reference/navml/widgets/dialog/color_selector/color_selector.md#colorselector)
- [RadioButtons](radio-buttons.md), [Control](control.md)
- [Bảng định kiểu](../06-stylesheets.md)
