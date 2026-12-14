<!-- source: 312ba75240ee -->
# Cluster

一列[复选框](check-boxes.md)和一列[单选按钮](radio-buttons.md)的共同之处，即 Turbo Vision 的 `TCluster`：一个自己绘制各项的 [Control](control.md)，每项是前面带标记的标题，用方向键在各项之间移动，并响应每一项的字母。需要一种有自己规则的选择时就派生它；某项的标记显示什么、Space 对它做什么，是子类之间的全部区别。

![一个对话框，五种配料中可以选两种；选满两种后，其余变灰](../../en/widgets/shots/cluster.svg)

## 在标记中

用 Python 写的子类可以像库中的 cluster 一样放在标记中，`items` 也像它们的一样被翻译：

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

一旦你的类放进了自己的模块，就在这里导入它（`from myapp.picks import Picks`）。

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

其余的由基类完成：方向键会跳过变灰的项，点击或字母不会选中这样的项，标记来自应用程序的外观（`[X]`、`(•)` 或方框）。比项数矮的 cluster 会延续到第二列。

类型选择器按类名匹配整个继承层次，所以 `Cluster::item:disabled` 已经让不能选的项变灰；它的颜色由它自己给出，这里用对话框的 cluster 颜色：

```nss
Picks                   { fg: $dialog-cluster-normal-fg; bg: $dialog-cluster-normal-bg }
Picks::item:selected    { fg: $dialog-cluster-selected-fg; bg: $dialog-cluster-selected-bg }
Picks::shortcut         { fg: $dialog-cluster-shortcut-fg }
```

改为派生 `CheckBoxes`，就连它的外观也一并继承。

## 子类覆盖的方法

| 方法 | 基类的返回值 | 决定什么 |
|---|---|---|
| `chosen(index)` | `False` | 该项是否打开。 |
| `toggle(index)` | 什么也不做 | Space、点击或该项的字母做什么。 |
| `mark_index(index)` | 选中时为 `1`，否则为 `0` | 显示五种标记中的哪一种：`[ ]`、`[X]`、`[?]`、`( )`、`(•)`。 |
| `mark_states(index)` | `{"checked": chosen}` | 给 `::mark` 部件设置样式所依据的状态。 |
| `item_enabled(index)` | 它在 `enable_mask` 中的位 | 它能否被选中。 |

## 属性

| 属性 | 默认值 | 说明 |
|---|---|---|
| `items` | `[]` | 各个标题，每个可带一个 `~letter~`。 |
| `value` | `0` | 选中的内容；含义由子类决定（每项一位，或一个索引）。 |
| `sel` | `0` | 键盘所在的项。移动它不等于选择。 |
| `enable_mask` | `-1` | 每项一位：清零的位使该项变灰。 |
| `tooltips` | `[]` | 每项一个，与 `items` 一一对应；`""` 时退回 cluster 的 `tooltip`。 |
| `look` (style) | `auto` | 标记样式：`auto` 跟随应用程序，或按名称指定一套。 |

部件：`::item`、`::mark` 和 `::shortcut`，状态有 `:selected`（获得焦点时键盘所在的项）和 `:disabled`。按键：Up/Down 移动，Left/Right 移动一列，Home/End，Space 切换。

## 另请参阅

- [库参考中的 `Cluster`](../../../reference/navml/widgets/dialog/cluster/cluster.md#cluster)
- [CheckBoxes](check-boxes.md) 和 [RadioButtons](radio-buttons.md)，库中的两种
- [Control](control.md)，它的基类
