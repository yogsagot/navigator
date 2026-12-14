<!-- source: 312ba75240ee -->
# Cluster

一欄[核取方塊](check-boxes.md)與一欄[選項按鈕](radio-buttons.md)的共同之處，即 Turbo Vision 的 `TCluster`：一個自行繪製其項目的 [Control](control.md)，每個項目是一個前面帶有標記符號的標題；它以方向鍵在項目之間移動，並回應每個項目的字母。要為帶有自己規則的選擇建立控制項，就繼承它；項目的標記符號顯示什麼、Space 對它做什麼，就是子類別的全部差異。

![一個對話方塊，可以從五種配料中選兩種；選了兩種之後，其餘的就變灰](../../en/widgets/shots/cluster.svg)

## 在標記中

以 Python 撰寫的子類別在標記中的放法與程式庫的 cluster 相同，`items` 也像它們的一樣會被翻譯：

```nml
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog

#: Two of five, the cluster on this page's Python half standing in as CheckBoxes.
Toppings(Dialog):
    modal_width: 34
    modal_height: 12
    title: "Pizza"
    buttons: "ok"

    CheckBoxes:
        id: picks
        x: 3
        y: 2
        width: 28
        height: 5
        items: ["~C~heese", "~H~am", "~M~ushrooms", "~O~lives", "~P~ineapple"]
        value: 0b00101
```

等它放進自己的模組後，就在這裡改為匯入您自己的類別（`from myapp.picks import Picks`）。

## 在 Python 中

<!-- shot: 40x14 -->
```python
from navkit.reactive import reactive
from navml.widgets.dialog.cluster import Cluster
from navml.widgets.dialog.dialog import Dialog


class Picks(Cluster):
    """Check boxes that allow at most `limit` ticks: the rest grey out once that many are."""

    limit: int = reactive(2)

    def chosen(self, index: int) -> bool:
        return bool(self.value >> index & 1)

    def count(self) -> int:
        return bin(self.value).count("1")

    def item_enabled(self, index: int) -> bool:
        return super().item_enabled(index) and (self.chosen(index) or self.count() < self.limit)

    def toggle(self, index: int) -> None:
        self.value ^= 1 << index


def example() -> Dialog:
    dialog = Dialog(title="Pizza", buttons="ok", modal_width=34, modal_height=12)
    Picks(parent=dialog, x=3, y=2, width=28, height=5, limit=2, value=0b00101,
          items=["~C~heese", "~H~am", "~M~ushrooms", "~O~lives", "~P~ineapple"])
    return dialog
```

其餘的由基底類別處理：方向鍵會跳過變灰的項目，點按或字母不會選取它，而標記符號來自應用程式的外觀（`[X]`、`(•)` 或方框）。高度容納不下所有項目的 cluster 會延續到第二欄。

型別選擇器依類別名稱比對整個繼承階層，所以 `Cluster::item:disabled` 已經會讓它不能選的項目變灰；它的顏色要由它自己指定，這裡用的是對話方塊的 cluster 顏色：

```nss
Picks                   { fg: $dialog-cluster-normal-fg; bg: $dialog-cluster-normal-bg }
Picks::item:selected    { fg: $dialog-cluster-selected-fg; bg: $dialog-cluster-selected-bg }
Picks::shortcut         { fg: $dialog-cluster-shortcut-fg }
```

若改為繼承 `CheckBoxes`，就連它的外觀也一併繼承。

## 子類別覆寫的方法

| 方法 | 基底類別的答覆 | 決定什麼 |
|---|---|---|
| `chosen(index)` | `False` | 項目是否為開啟狀態。 |
| `toggle(index)` | 什麼也不做 | Space、點按或項目的字母做什麼。 |
| `mark_index(index)` | 已選為 `1`，否則為 `0` | 顯示五個標記符號中的哪一個：`[ ]`、`[X]`、`[?]`、`( )`、`(•)`。 |
| `mark_states(index)` | `{"checked": chosen}` | 為 `::mark` 部件設定樣式所依據的狀態。 |
| `item_enabled(index)` | 它在 `enable_mask` 中的位元 | 它是否可以被選。 |

## 屬性

| 屬性 | 預設值 | 說明 |
|---|---|---|
| `items` | `[]` | 各個標題，每個可帶一個 `~letter~`。 |
| `value` | `0` | 所選的內容；其含義由子類別決定（每個項目一個位元，或一個索引）。 |
| `sel` | `0` | 鍵盤所在的項目。移動它不等於選擇。 |
| `enable_mask` | `-1` | 每個項目一個位元：清除的位元會讓該項目變灰。 |
| `tooltips` | `[]` | 每個項目一個，與 `items` 一一對應；`""` 則改用 cluster 的 `tooltip`。 |
| `look`（樣式） | `auto` | 標記符號：`auto` 跟隨應用程式，或依名稱指定一組。 |

部件：`::item`、`::mark` 和 `::shortcut`，帶有 `:selected`（具有焦點時鍵盤所在的項目）和 `:disabled`。按鍵：Up/Down 移動，Left/Right 移動一欄，Home/End，Space 切換。

## 另請參閱

- [程式庫參考中的 `Cluster`](../../../reference/navml/widgets/dialog/cluster/cluster.md#cluster)
- [CheckBoxes](check-boxes.md) 與 [RadioButtons](radio-buttons.md)，程式庫提供的兩種
- [Control](control.md)，它的基底類別
