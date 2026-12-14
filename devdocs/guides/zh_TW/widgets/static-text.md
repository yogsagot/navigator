<!-- source: ca0c83f4b971 -->
# StaticText

一段會自動換行、從不取得鍵盤的文字：Turbo Vision 的 `TStaticText`。對話方塊自己要說的話就放在這裡面。屬於某個控制項、並能讓它取得焦點的標題，則應該用 [Label](label.md)。

![對話方塊中的靜態文字：一段自動換行的段落和一行置中的文字](../../en/widgets/shots/static-text.svg)

## 在標記中

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText

#: Say what the program is.
AboutDialog(Dialog):
    modal_width: 46
    modal_height: 12
    title: "About"
    buttons: "ok"

    StaticText:
        x: 2
        y: 2
        height: 3
        anchors:
            right: 2
        wrap: True
        text: "A two-panel file manager for POSIX terminals, in the manner of DOS Navigator."

    StaticText:
        x: 2
        y: 6
        anchors:
            right: 2
        align: "center"
        links: True
        text: "https://github.com/yogsagot/navigator"
```

除非另有指定，`StaticText` 只有一列高：要自動換行的文字請給它 `height`。

## 在 Python 中

<!-- shot: 52x14 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText


def example() -> Dialog:
    dialog = Dialog(title="About", buttons="ok", modal_width=46, modal_height=12)
    StaticText(parent=dialog, x=2, y=2, width=42, height=3, wrap=True,
               text="A two-panel file manager for POSIX terminals, in the manner of DOS Navigator.")
    StaticText(parent=dialog, x=2, y=6, width=42, align="center", links=True,
               text="https://github.com/yogsagot/navigator")
    return dialog
```

指派 `text` 即可變更它顯示的內容；它會重繪。

## 屬性

| 屬性 | 預設值 | 說明 |
|---|---|---|
| `text` | `""` | 文字。可以包含換行，以及一段以快捷鍵顏色繪製的 `~A~`。 |
| `align` | `"left"` | `left`、`center` 或 `right`，每一行分別對齊。 |
| `wrap` | `False` | 把比控制項寬的一行斷到下一行；關閉時，該行會被截斷。 |
| `links` | `False` | 把文字中的 `http://` 或 `https://` 位址寫成終端機可以開啟的超連結。 |

## 另請參閱

- [程式庫參考中的 `StaticText`](../../../reference/navml/widgets/dialog/static_text/static_text.md#statictext)
- [Label](label.md)、[Button](button.md)
- [對話方塊與控制項](../09-dialogs-and-controls.md)
