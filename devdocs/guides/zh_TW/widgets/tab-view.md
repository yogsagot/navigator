<!-- source: 3fe14bd186e9 -->
# TabView

一列標籤頁後面的多個頁面，一次只顯示一頁：用來容納多組設定的對話方塊。每個子控制項都是一頁，它的標籤頁以該頁的 `title` 為標題。`TabPage` 就是除此之外什麼都沒有的頁面：一個有標題的容器，其中的控制項保留對話方塊的 id。

![一個有三個標籤頁的對話方塊，顯示其 General 頁](../../en/widgets/shots/tab-view.svg)

## 在標記中

```nml
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field
from navml.widgets.dialog.tab_page import TabPage
from navml.widgets.dialog.tab_view import TabView

#: Options, a page to a group.
OptionsDialog(Dialog):
    modal_width: 50
    modal_height: 13
    title: "Options"

    TabView:
        id: tabs
        y: 1
        height: 8
        anchors:
            left: 0
            right: 0
        tooltips: ["How it starts", "What it shows", "Where files go"]

        TabPage:
            id: general
            title: "General"

            CheckBoxes:
                id: startup
                x: 2
                y: 2
                height: 2
                anchors:
                    right: 2
                items: ["~R~estore the desktop", "~S~how the clock"]

        TabPage:
            id: display
            title: "Display"

        TabPage:
            id: paths
            title: "Paths"

            Field:
                id: temp
                x: 2
                y: 2
                anchors:
                    right: 2
                label_text: "~T~emporary"
                label_width: 11
```

頁面的第一列是標籤頁的基線：從 `y: 1` 或更低的位置開始配置它的控制項，就像在第一列是框線的對話方塊中一樣。不論位於哪一頁，每個 id 都屬於對話方塊（`dialog.temp.value`）。

## 在 Python 中

<!-- shot: 56x16 -->
```python
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.tab_page import TabPage
from navml.widgets.dialog.tab_view import TabView


def example() -> Dialog:
    dialog = Dialog(title="Options", modal_width=50, modal_height=13)
    tabs = TabView(parent=dialog, x=0, y=1, width=50, height=8)
    general = TabPage(parent=tabs, title="General")
    CheckBoxes(parent=general, x=2, y=2, width=44, height=2,
               items=["~R~estore the desktop", "~S~how the clock"], value=0b10)
    TabPage(parent=tabs, title="Display")
    TabPage(parent=tabs, title="Paths")
    return dialog
```

任何控制項都可以是一頁：有 `title` 屬性的自訂元件和 `TabPage` 一樣可行。以 `tabs.select(index)` 切換頁面，絕不要指派 `current`：`select` 還會隱藏其他頁面並移動鍵盤。

## 屬性

| 屬性 | 預設值 | 說明 |
|---|---|---|
| `current` | `0` | 顯示中頁面的索引。以 `select()` 變更它。 |
| `side` | `"top"` | `top`：頁面上方有框的標籤頁；`left`：頁面旁邊的一欄標籤頁；`simple`：一條橫線上方的純標題。 |
| `tooltips` | `[]` | 每個標籤頁的工具提示，與各頁一一對應。 |
| `joins_frame` | `False` | 標籤列的兩端是否位於父控制項的框線上，以 T 形接點與之相接。 |
| `TabPage.title` | `""` | 該頁標籤頁上的標題。 |

樣式屬性：`border`（`single`）用於標籤頁和基線；部件有 `::tab`、`::selected`、`::arrow` 和 `::current`。

| 方法 | 作用 |
|---|---|
| `select(index)` | 只顯示第 *index* 頁並把鍵盤交給它 |
| `pages` | 各頁，依標籤頁順序 |
| `page_of(widget)` | 控制項所在的頁面 |

## 按鍵

| 按鍵 | 作用 |
|---|---|
| Ctrl+PgDn、Ctrl+PgUp | 下一頁或上一頁，在頁面上任何地方皆可（也可用 Ctrl+Tab、Ctrl+Shift+Tab） |
| PgDn、PgUp | 同上，除非擁有鍵盤的控制項自行使用它們 |
| Left、Right、Home、End | 鍵盤在標籤列上時：切換到另一個標籤頁 |
| Tab | 從標籤列進入頁面，回到鍵盤上次在該頁的位置 |

標籤列在對話方塊的 Tab 順序中排在最後，位於按鈕之後。點按標籤頁會選取它；放不下的標籤頁會在 `←` 和 `→` 之間捲動。

## 另請參閱

- [程式庫參考中的 `TabView`](../../../reference/navml/widgets/dialog/tab_view/tab_view.md#tabview)
- [程式庫參考中的 `TabPage`](../../../reference/navml/widgets/dialog/tab_page/tab_page.md#tabpage)
- [TabStrip](tab-strip.md)、[Dialog](dialog.md)、[StackLayout](stack-layout.md)
