<!-- source: ca7062c22550 -->
# MenuBox

一個開啟的選單：有框線的一欄項目，其中一個被選取，繪製方式與 Turbo Vision 的 `TMenuBox.Draw` 相同。[MenuBar](menu-bar.md) 在它的標題下方展開一個，[PopupMenu](popup-menu.md) 則可在任何地方開啟一個；`MenuBox` 是它們所繪製的東西，本身不接收任何按鍵。

![一個標題為「Edit」的選單方塊，第二個項目被選取，另有一個以灰色顯示](../../en/widgets/shots/menu-box.svg)

應用程式很少自己建立方塊：它撰寫 [SubMenu](menu-bar.md#submenumenuitem-和-menuline)，再讓選單列或快顯選單開啟它。要繪製一個不接收鍵盤的選單（例如預覽）時，才直接建立一個。

## 在標記中

方塊顯示的是一個 `SubMenu` 的項目；方塊本身由開啟它的一方建立：

```nml
from navml.widgets.dialog.commands import ClipboardCopy, ClipboardCut, ClipboardPaste
from navml.widgets.menu.menu_item import MenuItem
from navml.widgets.menu.menu_line import MenuLine
from navml.widgets.menu.sub_menu import SubMenu

#: The entries an Edit box shows.
EditMenu(SubMenu):
    text: "~E~dit"
    MenuItem: text='Cu~t~', command=ClipboardCut
    MenuItem: text='~C~opy', command=ClipboardCopy
    MenuItem: text='~P~aste', command=ClipboardPaste
```

## 在 Python 中

<!-- shot: 32x10 -->
```python
from navml.widgets.dialog.commands import ClipboardCopy, ClipboardCut, ClipboardPaste, SelectAll
from navml.widgets.menu.menu_box import MenuBox
from navml.widgets.menu.sub_menu import SubMenu


def example() -> MenuBox:
    menu = SubMenu(text="~E~dit")
    menu.add_item("Cu~t~", ClipboardCut, key="Shift-Del")
    menu.add_item("~C~opy", ClipboardCopy, key="Ctrl-Ins")
    menu.add_item("~P~aste", ClipboardPaste, key="Shift-Ins").disabled = True
    menu.add_line()
    menu.add_item("Select ~a~ll", SelectAll)
    box = MenuBox(menu, title="Edit")
    width, height = MenuBox.measure(menu, title="Edit")
    box.pin_rect(2, 1, width, height)    # a box keeps the size it is opened with
    box.current = 1
    return box
```

`MenuBox.measure(menu)` 是 *menu* 的方塊所佔的 `(width, height)`：最寬的項目加六，再加它的按鍵和兩個空格，不小於十；每個項目一列，框線再加兩列。開啟時比這更矮的方塊會捲動，在有項目被隱藏的那一側框線上顯示 `▲` 和 `▼`。

## 屬性

| 名稱 | 預設值 | 說明 |
|---|---|---|
| `menu` | `None` | 顯示的 `SubMenu`；建構函式的第一個引數。 |
| `current` | `-1` | 被選取的項目，為 `entries()` 中的索引；-1 表示沒有。 |
| `title` | `""` | 置中於上框線的標題；方塊會加寬以容納它。 |
| `footer` | `""` | 置中於下框線的標題。 |
| `behind` | `None` | 以其觀點決定哪些項目啟用的控制項。 |
| `shadow` | `True` | 投下 Turbo Vision 的陰影。 |

項目在 `disabled` 時，或從 `behind` 無法執行它的命令時，會以灰色顯示；處於開啟狀態的切換項目會打勾 `√`。它供樣式表使用的部件：`MenuBox::item` 和 `MenuBox::hotkey`，各有 `:selected` 和 `:disabled`。

## 按鍵

無：由開啟它的選單列或快顯選單移動 `current` 並做出選擇。它們以 `step(delta)`、`move(delta)` 和 `page(delta)` 移動它，並略過分隔線。

## 另請參閱

- [程式庫參考中的 `MenuBox`](../../../reference/navml/widgets/menu/menu_box/menu_box.md#menubox)
- [MenuBar](menu-bar.md)、[PopupMenu](popup-menu.md)、[ContextMenu](context-menu.md)
- [視窗與選單](../10-windows-and-menus.md)
