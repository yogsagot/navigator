<!-- source: 54ae5f94b021 -->
# ColorSelector

PC 十六種顏色排成的四乘四方格，其中一種被選取：Turbo Vision 的 `TColorSelector`。它的搭檔 `ColorDisplay` 會以正在選擇的顏色顯示一段範例文字。Navigator 中的 *選項 > 顏色* 就是用它們建構的。

![前景與背景顏色選擇器，以及以所選顏色組合顯示的範例文字](../../en/widgets/shots/color-selector.svg)

## 在標記中

`color` 是 `COLORS` 中的索引，`COLORS` 是依屬性位元組順序排列的十六個名稱。繫結到兩個選擇器的 `ColorDisplay` 會隨著它們的變化而跟著變：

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

## 在 Python 中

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

選擇器寬十二欄（四格，每格三欄）、高四列。`choose(index)` 就是按鍵或點按所做的事；當呼叫端持有的顏色不是這十六種之一時，`color` 為 `-1`，此時不會標記任何一格。

## 屬性

| 控制項 | 屬性 | 預設值 | 說明 |
|---|---|---|---|
| `ColorSelector` | `color` | `-1` | 所選顏色在 `COLORS` 中的索引，或 `-1` 表示沒有。 |
| `ColorDisplay` | `sample` | `Style()` | 繪製範例所用的樣式。 |
| `ColorDisplay` | `text` | `" Text "` | 顯示的內容，在整個檢視範圍中重複（會被翻譯）。 |

顏色依名稱繪製，所以 `blue` 就是終端機（或固定的調色盤）畫出的藍色。`ColorDisplay` 永遠不會取得鍵盤。

## 按鍵

| 按鍵 | 作用 |
|---|---|
| Left, Right | 上一個或下一個顏色，到頭會繞回 |
| Up, Down | 上移或下移一列；超出邊緣時移到下一欄，所以按住按鍵會走過每一種顏色 |

點按會選擇指標下的那一格；停留在某一格上會顯示該顏色的名稱。

## 另請參閱

- [程式庫參考中的 `ColorSelector`](../../../reference/navml/widgets/dialog/color_selector/color_selector.md#colorselector)
- [RadioButtons](radio-buttons.md)、[Control](control.md)
- [樣式表](../06-stylesheets.md)
