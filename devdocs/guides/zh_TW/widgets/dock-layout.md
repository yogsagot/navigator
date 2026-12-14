<!-- source: c47ab470ac06 -->
# DockLayout

子項停靠在各個邊緣，剩下的中間部分則被填滿。每個子項用自己的 `dock` 樣式提示說明停靠在哪裡，用 `basis` 說明有多厚。它自己什麼也不繪製；這裡它在對話方塊中容納兩個清單和兩行文字。

![一個對話方塊：一行文字停靠在頂端、一行在底端，一個清單在左側，另一個清單填滿其餘空間](../../en/widgets/shots/dock-layout.svg)

## 在標記中

提示寫在子項的 `style:` 區塊中。停靠邊緣的子項依出現的順序，從剩下的空間切下自己的長條，所以第一個 `top` 在最上面，而在它之後的 `left` 從它下方開始。

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.layout.dock_layout import DockLayout

#: A browser: folders on the left, their files filling the rest.
BrowseDialog(Dialog):
    modal_width: 50
    modal_height: 15
    title: "Browse"
    buttons: "ok"

    DockLayout:
        x: 2
        y: 2
        width: 46
        height: 8

        StaticText:
            text: "/home/user"
            style:
                dock: top
                basis: 1

        StaticText:
            text: "3 folders, 4 files"
            style:
                dock: bottom
                basis: 1

        ListViewer:
            id: folders
            items: ["bin", "docs", "src"]
            style:
                dock: left
                basis: 14

        ListViewer:
            id: files
            items: ["LICENSE", "Makefile", "README.md", "setup.cfg"]
```

## 在 Python 中

同樣的提示用 `merge_style` 給定，可以是對應或宣告字串：

<!-- shot: 56x17 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.layout.dock_layout import DockLayout


def example() -> Dialog:
    dialog = Dialog(title="Browse", buttons="ok", modal_width=50, modal_height=15)
    dock = DockLayout(parent=dialog, x=2, y=2, width=46, height=8)
    path = StaticText(parent=dock, text="/home/user")
    path.merge_style({"dock": "top", "basis": 1})
    count = StaticText(parent=dock, text="3 folders, 4 files")
    count.merge_style("dock: bottom; basis: 1")
    folders = ListViewer(parent=dock, items=["bin", "docs", "src"])
    folders.merge_style({"dock": "left", "basis": 14})
    ListViewer(parent=dock, items=["LICENSE", "Makefile", "README.md", "setup.cfg"])  # fills the rest
    return dialog
```

## 從每個子項讀取的提示

| 提示 | 預設值 | 說明 |
|---|---|---|
| `dock` | `fill` | `top`、`bottom`、`left`、`right`、`fill` 或 `none`。 |
| `basis` | `0` | 子項沿其邊緣的厚度：`top` 與 `bottom` 為列數，`left` 與 `right` 為欄數。 |

- 每個 `fill` 子項都得到**同一個**剩餘矩形，所以多個 `fill` 子項會成為圖層，後面的繪製在前面的上方；不論它們在子項中出現在哪裡，都在所有邊緣子項之後才擺放。
- `none` 不更動子項的幾何：用於浮在其餘內容之上的東西。
- 隱藏的子項不會得到長條，由其他子項佔用它的空間。

版面配置本身沒有自己的屬性。

## 另請參閱

- [程式庫參考中的 `DockLayout`](../../../reference/navml/widgets/layout/dock_layout/dock_layout.md#docklayout)
- [StackLayout](stack-layout.md), [HorizontalLayout](horizontal-layout.md), [VerticalLayout](vertical-layout.md), [GridLayout](grid-layout.md)
- [對話方塊與控制項](../09-dialogs-and-controls.md#版面配置)
