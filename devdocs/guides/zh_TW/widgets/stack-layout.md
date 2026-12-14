<!-- source: 420e7b47ef62 -->
# StackLayout

每個子控制項都覆蓋整個區域，一個疊在另一個上面。子控制項的順序就是它們堆疊的方式：第一個最先繪製。它本身不繪製任何東西。要一次只顯示一層，就繫結其他各層的 `visible`；這裡由選項按鈕選擇堆疊顯示哪一個清單。

![一個對話方塊，清單上方有兩個選項按鈕：堆疊顯示第一個按鈕所選的清單](../../en/widgets/shots/stack-layout.svg)

## 在標記中

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.dialog.radio_buttons import RadioButtons
from navml.widgets.layout.stack_layout import StackLayout

#: One list or the other, in the same place.
ViewDialog(Dialog):
    modal_width: 40
    modal_height: 14
    title: "View"
    buttons: "ok"

    RadioButtons:
        id: view
        x: 2
        y: 2
        width: 36
        height: 1
        items: ["~F~olders", "F~i~les"]

    StackLayout:
        x: 2
        y: 4
        width: 36
        height: 5

        ListViewer:
            items: ["bin", "docs", "src"]
            visible: view.value == 0

        ListViewer:
            items: ["LICENSE", "Makefile", "README.md"]
            visible: view.value == 1
```

## 在 Python 中

`bind` 就是 `visible: view.value == 0` 這樣的標記行編譯後的結果：

<!-- shot: 46x16 -->
```python
from navkit.reactive import bind
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.dialog.radio_buttons import RadioButtons
from navml.widgets.layout.stack_layout import StackLayout


def example() -> Dialog:
    dialog = Dialog(title="View", buttons="ok", modal_width=40, modal_height=14)
    view = RadioButtons(parent=dialog, x=2, y=2, width=36, height=1, items=["~F~olders", "F~i~les"])
    stack = StackLayout(parent=dialog, x=2, y=4, width=36, height=5)
    folders = ListViewer(parent=stack, items=["bin", "docs", "src"])
    files = ListViewer(parent=stack, items=["LICENSE", "Makefile", "README.md"])
    folders.visible = bind(lambda w: view.value == 0)
    files.visible = bind(lambda w: view.value == 1)
    return dialog
```

隱藏的層不會被繪製，也不在 Tab 順序中，所以鍵盤永遠只會到達顯示中的那一層。

## 屬性

此版面配置沒有自己的屬性，子控制項的 `basis` 和 `grow` 提示也會被忽略：一層沒有可以要求的份額。每個可見的子控制項都得到版面配置的整個矩形。

## 另請參閱

- [程式庫參考中的 `StackLayout`](../../../reference/navml/widgets/layout/stack_layout/stack_layout.md#stacklayout)
- [TabView](tab-view.md)，在標籤頁後面一次顯示一頁
- [DockLayout](dock-layout.md)、[GridLayout](grid-layout.md)、[HorizontalLayout](horizontal-layout.md)
- [反應式值](../04-reactive.md)
