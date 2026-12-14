<!-- source: c7cb46934b2d -->
# Widget

navkit 的基底類別，畫面上的一切都是它：父項中的一個矩形，帶有子項、來自樣式表的樣式，以及繪製它的 `render`。您自己的控制項 (widget) 是一個子類別，把狀態宣告為 `reactive` 欄位並繪製它們；任何改變這些欄位的動作都會讓它重繪。

![由自訂控制項繪製的三個量表：CPU、Memory 和 Disk](../../en/widgets/shots/widget.svg)

## 在標記中

根沒有基底類別的文件（`Name:`）衍生自 `Widget`。標記用其他控制項組成控制項；自己繪製的控制項則在手寫的那一半的 `render` 中繪製。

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

## 在 Python 中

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

一般的 `Widget` 子類別只接受基底類別的關鍵字引數（幾何、`parent`、`inline_style`）：它自己的反應式欄位在建立之後才指派。標記元件和 [Control](control.md) 則也以關鍵字引數接受它們自己的欄位。一般的 `Widget` 會把子項排入自己的大小中，除非某一邊是繫結的：`pin_rect` 會繫結全部四邊。

樣式表以名稱為新類別設定樣式，並在 `::` 之後指定它的部件：

```nss
Level            { fg: white; bg: blue }
Level::bar       { fg: yellow }
```

文字用 `draw_text` 或 `draw_runs` 繪製，絕不逐格繪製，這樣希伯來文和阿拉伯文才會以正確的順序呈現。

## 子類別使用的成員

| 名稱 | 說明 |
|---|---|
| `x`, `y`, `width`, `height` | 它在父項中的位置。繫結它們（`bind(lambda w: ...)`、`pin_rect`、`pin_edges`、`fill_parent`）才能保持住。 |
| `visible` | 它及其子項是否會被繪製和觸及。 |
| `can_focus` | 它是否取得鍵盤；`focus()` 把鍵盤交給它。 |
| `tooltip` | 滑鼠停在它上面時顯示的內容；繪製多樣東西的控制項用 `tooltip_at(x, y)`。 |
| `inline_style`, `merge_style()` | 它自己的宣告，蓋過樣式表的。`style` 由兩者計算而來。 |
| `parts`, `part_style(name, **states)` | 它以各自外觀繪製的各個部分，以及每個部分在某種狀態下的外觀。 |
| `default_height` | 未給定高度時的高度。 |
| `render(surface)` | 在它自己的座標中繪製它。 |
| `mounted()`, `unmounting()` | 它加入和離開活動樹的時候：副作用和計時器在這裡開始和停止。 |
| `on_key`, `on_mouse_click`, `on_<event>` | 處理常式，全都是 `async`；`True` 表示已處理。 |
| `keys` | 按鍵表，`{"ctrl+s": Save}`。 |
| `add(child)`, `remove(child)` | 它的子項。 |
| `emit(event)` | 把事件送給它及其祖先。 |

## 另請參閱

- [程式庫參考中的 `Widget`](../../../reference/navkit/widget.md#widget)
- [Control](control.md)，對話方塊中所有可取得焦點之物的基底
- [從 Python 使用控制項](../11-widgets-from-python.md) 與 [樣式表](../06-stylesheets.md)
