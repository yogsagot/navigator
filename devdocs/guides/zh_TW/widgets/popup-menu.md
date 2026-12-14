<!-- source: 2dc25dfcc489 -->
# PopupMenu

一個單獨開啟的選單方塊，可出現在任何地方，並以所選的項目作答：Turbo Vision 的 `TMenuPopup`，也就是 DOS Navigator 在面板上方提供磁碟機代號時所執行的東西。它的執行方式與對話方塊相同：`execute()` 傳回所選的 `MenuItem`，按 Esc 則傳回 None。

![一個標題為「Go to」的快顯選單，其 Recent 子選單在旁邊開啟](../../en/widgets/shots/popup-menu.svg)

它的項目不需要命令：快顯選單以項目作答，由呼叫端據此採取行動。確實指定了命令的項目，在沒有任何東西能執行該命令時會以灰色顯示。

## 在標記中

項目是一個 `SubMenu`，像任何選單一樣宣告；快顯選單則從 Python 建立並執行：

```nml
from navml.widgets.menu.menu_item import MenuItem
from navml.widgets.menu.menu_line import MenuLine
from navml.widgets.menu.sub_menu import SubMenu

#: Where Go to can take a panel.
GoToMenu(SubMenu):
    text: "Go to"
    footer: "Ins add"
    MenuItem: text='~1~ /home/user'
    MenuItem: text='~2~ /etc'
    MenuItem: text='~3~ /var/log'
    MenuLine:
    SubMenu: text='~R~ecent'
        id: recent
        MenuItem: text='/srv/backup'
        MenuItem: text='/tmp'
```

## 在 Python 中

<!-- shot: 50x12 -->
```python
from navml.widgets.menu.popup_menu import PopupMenu
from navml.widgets.menu.sub_menu import SubMenu


def example() -> PopupMenu:
    menu = SubMenu()
    for key, path in enumerate(("/home/user", "/etc", "/var/log"), 1):
        menu.add_item(f"~{key}~ {path}")
    menu.add_line()
    recent = menu.add_submenu("~R~ecent")
    recent.add_item("/srv/backup")
    recent.add_item("/tmp")
    # The box's corner at 4, 1; Recent (entry 4) opened, its first entry selected.
    return PopupMenu(menu, 4, 1, title="Go to", submenu=(4, 0))
```

從處理常式啟動的任務中執行它，絕不在處理常式內 await，然後讀取答案：

```python
from navml.widgets.menu.popup_menu import PopupMenu


async def go_to(app, menu, panel) -> None:
    popup = PopupMenu(menu, 4, 1, title="Go to", keys=("insert",))
    chosen = await popup.execute(app)
    if popup.pressed == "insert":
        ...                                    # Ins closed it on popup.selected
    elif chosen is not None:
        panel.path = chosen.text.split(" ", 1)[-1]
```

## 屬性

全部都是建構函式的引數：`PopupMenu(menu, x, y, *, ...)`。

| 引數 | 預設值 | 說明 |
|---|---|---|
| `menu` | 一個空的 `SubMenu` | 各個項目。 |
| `x`、`y` | `0`、`0` | 方塊在螢幕上的左上角；放不下時會移回螢幕內。 |
| `current` | `-1` | 開啟時選取的項目；-1 表示第一個可選取的項目。 |
| `title`、`footer` | `""` | 方塊上框線和下框線中的標題。 |
| `behind` | `None` | 以其觀點決定項目的命令是否啟用的控制項。 |
| `keys` | `()` | 以目前選取的項目關閉方塊的按鍵；`pressed` 指出是哪一個，`selected` 指出在何處。 |
| `buttons` | `("left",)` | 用來選擇的滑鼠按鈕；右鍵選單會加上 `"right"`。 |
| `submenu` | `None` | `(index, current)`：第一個方塊中立即開啟的子選單，以及其中要選取的項目。 |
| `hints` | `()` | 它開啟期間按鍵列顯示的內容，為 `(label, caption)` 配對。 |
| `help_topic` | `""` | 所選項目沒有指定主題時，F1 顯示的內容。 |

它關閉之後，`selected` 是當時所選項目的索引，`pressed` 是 `keys` 中關閉它的按鍵，或 None。比螢幕高的方塊會被裁切成螢幕的高度並捲動。

## 按鍵

| 按鍵 | 作用 |
|---|---|
| Up、Down、Home、End | 移動，略過分隔線並循環 |
| PgUp、PgDn | 方塊會捲動時，移動一個方塊的高度 |
| Enter、標示的字母 | 選擇；子選單會在其項目旁開啟 |
| Right、Left | 開啟選取的子選單；關閉最上層的方塊 |
| Esc | 關閉最上層的方塊；最後一個會以 None 作答 |
| F1 | 說明：所選項目的 `help_topic` |

點按會選擇放開滑鼠時所在的項目；在所有方塊之外按下會關閉快顯選單。

## 另請參閱

- [程式庫參考中的 `PopupMenu`](../../../reference/navml/widgets/menu/popup_menu/popup_menu.md#popupmenu)
- [MenuBox](menu-box.md)、[ContextMenu](context-menu.md)、[MenuBar](menu-bar.md)
- [視窗與選單](../10-windows-and-menus.md)
