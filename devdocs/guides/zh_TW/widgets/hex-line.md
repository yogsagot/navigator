<!-- source: 3ba862d1356b -->
# HexLine

另一列文字的位元組，以十六進位數對顯示，並以十六進位編輯：DOS Navigator 的 `THexLine`，檢視器的 *尋找* 方塊把它放在 *搜尋* 下方。它顯示並編輯其 `link` 所指名的 [InputLine](input-line.md) 的文字；在任一邊輸入都會同時改變兩者。

![一個對話方塊，有一列文字，其下方是以十六進位位元組表示的同一段文字](../../en/widgets/shots/hex-line.svg)

## 在標記中

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.hex_line import HexLine
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label

#: Search for text or bytes.
SearchDialog(Dialog):
    modal_width: 48
    modal_height: 11
    title: "Find"

    Label:
        x: 2
        y: 2
        width: 6
        text: "~T~ext"
        link: text

    InputLine:
        id: text
        x: 9
        y: 2
        anchors:
            right: 2

    Label:
        x: 2
        y: 4
        width: 6
        text: "~H~ex"
        link: bytes

    HexLine:
        id: bytes
        x: 9
        y: 4
        height: 1
        anchors:
            right: 2
        link: text
```

## 在 Python 中

<!-- shot: 54x13 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.hex_line import HexLine
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label


def example() -> Dialog:
    dialog = Dialog(title="Find", modal_width=48, modal_height=11)
    text = InputLine(parent=dialog, x=9, y=2, width=37, value="Navigator")
    hexes = HexLine(parent=dialog, x=9, y=4, width=37, height=1, link=text)
    Label(parent=dialog, x=2, y=2, width=6, text="~T~ext", link=text)
    Label(parent=dialog, x=2, y=4, width=6, text="~H~ex", link=hexes)
    return dialog
```

`data` 保存位元組。它們是以 `encoding` 表示的文字，但十六進位編輯可能產生在該編碼中不構成文字的位元組（UTF-8 中的 `FF`）：`data` 會保留它們，而文字列對無法解碼的部分顯示 `U+FFFD`。當您需要的是位元組時，請讀取 `data`，而不是文字。

## 屬性

| 屬性 | 預設值 | 說明 |
|---|---|---|
| `link` | `None` | 此列顯示其文字的 `InputLine`；在標記中，是同一份文件中的 `id`。 |
| `encoding` | `"utf-8"` | 文字以哪種編碼轉成位元組。 |
| `data` | `b""` | 位元組，每次編輯都整個取代。 |
| `cursor` | `0` | 游標所在的位元組。 |
| `low` | `False` | 游標是否在該位元組的低半位元組上。 |

## 按鍵

| 按鍵 | 作用 |
|---|---|
| `0`-`9`, `A`-`F` | 設定高半位元組，再設定低半位元組，然後前進；超過結尾時會先加入一個 `00` 位元組 |
| Left, Right | 移動一個半位元組 |
| Backspace | 刪除前一個位元組（游標在低半位元組上時，則是游標下的那個） |
| Delete | 刪除游標下的位元組 |
| Up | 上一個控制項，與 Shift+Tab 相同 |

其他可列印的按鍵都會被吞掉。Tab、Enter 和 Esc 屬於對話方塊。兩個游標會互相跟隨，而在鏡像畫面上，這一列仍保持從左到右。

## 另請參閱

- [程式庫參考中的 `HexLine`](../../../reference/navml/widgets/dialog/hex_line/hex_line.md#hexline)
- [InputLine](input-line.md)、[MaskedLine](masked-line.md)
- [對話方塊與控制項](../09-dialogs-and-controls.md)
