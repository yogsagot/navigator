<!-- source: 150e2eb92d86 -->
# Spacer

空白的空間：一個只用背景填滿其區域、其他什麼也不畫的控制項。在版面配置中，它佔用剩下的空間，把相鄰的控制項推開。這裡它讓 *Help* 留在一列按鈕的左邊，*OK* 與 *Cancel* 在右邊。

![一個按鈕彼此分開的對話方塊：Help 在左邊，OK 與 Cancel 在右邊](../../en/widgets/shots/spacer.svg)

## 在標記中

按鈕要求自己的寬度（`basis`），並且不分享剩餘空間（`grow: 0`）；間隔控制項什麼也不指定，所以它會伸展。

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.layout.horizontal_layout import HorizontalLayout
from navml.widgets.spacer import Spacer

#: Buttons of its own, apart.
SaveDialog(Dialog):
    modal_width: 50
    modal_height: 8
    title: "Save"
    buttons: "none"

    StaticText:
        x: 2
        y: 2
        width: 46
        text: "Save the changes to readme.txt?"

    HorizontalLayout:
        x: 2
        y: 4
        width: 46
        height: 2
        spacing: 1

        Button:
            text: "~H~elp"
            style:
                basis: 10
                grow: 0
        Spacer:
        Button:
            text: "~O~K"
            default: True
            style:
                basis: 10
                grow: 0
        Button:
            text: "~C~ancel"
            style:
                basis: 10
                grow: 0
```

## 在 Python 中

<!-- shot: 56x10 -->
```python
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.layout.horizontal_layout import HorizontalLayout
from navml.widgets.spacer import Spacer


def example() -> Dialog:
    dialog = Dialog(title="Save", buttons="none", modal_width=50, modal_height=8)
    StaticText(parent=dialog, x=2, y=2, width=46, text="Save the changes to readme.txt?")
    row = HorizontalLayout(parent=dialog, x=2, y=4, width=46, height=2, spacing=1)
    for caption in ("~H~elp", None, "~O~K", "~C~ancel"):
        if caption is None:
            Spacer(parent=row)                       # grows: the room between
        else:
            button = Button(caption, parent=row, default=caption == "~O~K")
            button.merge_style({"basis": 10, "grow": 0})
    return dialog
```

## 屬性

沒有自己的屬性。它以解析後樣式的背景繪製，所以樣式表規則或 `inline_style` 可以為它著色；在版面配置中，它接受任何子項都接受的 `basis` 與 `grow` 提示（除非另外指定，否則 `grow` 為 1）。

`Spacer` 只用 Python 寫成：一個帶有 `render` 的普通 `Widget` 子類別，沒有標記的那一半。它是只有 Python 的元件中最小的例子。

## 另請參閱

- [程式庫參考中的 `Spacer`](../../../reference/navml/widgets/spacer/spacer.md#spacer)
- [HorizontalLayout](horizontal-layout.md), [VerticalLayout](vertical-layout.md), [ButtonRow](button-row.md)
- [元件](../08-components.md)
