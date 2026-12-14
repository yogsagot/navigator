<!-- source: 5b7e60cc24ee -->
# ListViewer

一個帶游標、可捲動的清單，有自己的框線：Turbo Vision 的 `TListViewer`。它自己繪製每一列，所以一列可以是任何值，但絕不是控制項；清單比它的列數長時，右側框線上會出現捲軸。[TreeView](tree-view.md)、[FileList](file-list.md) 和 [HistoryList](history-list.md) 都是這種清單。

![對話方塊中的色彩配置清單，游標在「nord」上](../../en/widgets/shots/list-viewer.svg)

## 在標記中

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.list_viewer import ListViewer

#: Pick a colour scheme.
SchemeDialog(Dialog):
    modal_width: 36
    modal_height: 14
    title: "Colour scheme"

    Label:
        x: 2
        y: 2
        width: 20
        text: "~S~chemes"
        link: schemes

    ListViewer:
        id: schemes
        framed: False
        x: 3
        y: 3
        height: 6
        anchors:
            right: 3
        items: ["default", "dark", "norton", "nord", "gruvbox", "paper", "phosphor", "sepia"]
```

在對話方塊中，清單不帶自己的框線（`framed: False`），如同 DOS Navigator 的做法：對話方塊的框線就夠了，捲軸佔用最後一欄。`items` 和 `cursor` 只設定初值，從不繫結：清單會自行移動游標，而且清單必須整個替換，而非就地修改，才算是變更（`schemes.items = [*schemes.items, "ember"]`）。

## 在 Python 中

<!-- shot: 42x16 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.list_viewer import ListViewer

SCHEMES = ["default", "dark", "norton", "nord", "gruvbox", "paper", "phosphor", "sepia"]


def example() -> Dialog:
    dialog = Dialog(title="Colour scheme", modal_width=36, modal_height=14)
    schemes = ListViewer(parent=dialog, x=3, y=3, width=30, height=6, framed=False, items=SCHEMES, cursor=3)
    Label(parent=dialog, x=2, y=2, width=20, text="~S~chemes", link=schemes)
    schemes.focus()
    return dialog
```

`selected` 是游標下的項目（`schemes.selected == "nord"`），在空清單中為 `None`。

一列顯示什麼、框線上的標題以及 Enter 的意義，都是可以覆寫的方法：

```python
from typing import Any

from navml.widgets.dialog.list_viewer import ListViewer


class SchemeList(ListViewer):
    def row_text(self, index: int, item: Any) -> str:
        return f" {index + 1}. {item}"       # str(item) by default

    def title_text(self) -> str:
        return "Schemes"                     # written into the top frame

    def footer_text(self) -> str:
        return f"{len(self.items)} schemes"  # written into the bottom frame

    async def choose(self) -> bool:
        """Enter, or a double click on a row: close the dialog with it."""
        self.parent.close(self.selected)
        return True
```

## 屬性

| 屬性 | 預設值 | 說明 |
|---|---|---|
| `items` | `[]` | 列出的內容。只設定初值，從不繫結；要變更就替換它。 |
| `cursor` | `0` | 游標所在的列。只設定初值，從不繫結。 |
| `scroll` | `0` | 顯示的第一列；它會自動跟隨游標。 |
| `header` | `0` | 保留在上框線下方的行數，供欄標題使用。 |
| `framed` | `True` | 清單是否繪製自己的框線；關閉時，捲軸佔用最後一欄。 |
| `tooltips` | `[]` | 每個項目一個工具提示，依項目的順序。 |
| `page_keys` | `True` | PgUp 和 PgDn 是否翻頁清單；關閉時，它們會往外傳遞（交給標籤頁檢視）。 |
| `error` | `None` | 取代各列顯示的訊息。 |

游標列只在清單擁有鍵盤時顯示。

## 按鍵

| 按鍵 | 作用 |
|---|---|
| Up、Down | 上一列或下一列 |
| PgUp、PgDn | 向上或向下一頁 |
| Home、End | 第一列或最後一列 |
| Enter | `choose()`：在子類別定義之前，什麼也不做 |

點按會移動游標，按住按鈕可拖曳游標，超出邊緣時會捲動；按兩下是 `choose()`；滾輪一次捲動三列。

## 另請參閱

- [程式庫參考中的 `ListViewer`](../../../reference/navml/widgets/dialog/list_viewer/list_viewer.md#listviewer)
- [TreeView](tree-view.md)、[FileList](file-list.md)、[HistoryList](history-list.md)、[ScrollBar](scroll-bar.md)
- [對話方塊與控制項](../09-dialogs-and-controls.md)
