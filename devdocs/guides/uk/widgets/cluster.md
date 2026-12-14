<!-- source: 312ba75240ee -->
# Cluster

Те спільне, що мають колонка [прапорців](check-boxes.md) і колонка [перемикачів](radio-buttons.md), `TCluster` з Turbo Vision: [Control](control.md), який сам малює свої елементи, кожен — надпис із позначкою перед ним, переходить між ними стрілками й відповідає на літеру кожного елемента. Створіть підклас для вибору з власним правилом; уся різниця між підкласами — що показує позначка елемента і що робить із ним Space.

![Діалог, у якому можна вибрати дві начинки з п'яти; коли вибрано дві, решта недоступні](../../en/widgets/shots/cluster.svg)

## У розмітці

Підклас, написаний на Python, розміщується в розмітці так само, як кластери бібліотеки, а його `items` перекладаються так само, як їхні:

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

Імпортуйте на цьому місці власний клас (`from myapp.picks import Picks`), щойно він опиниться в окремому модулі.

## У Python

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

Решту робить базовий клас: стрілки минають недоступний елемент, клацання чи літера його не вибирають, а позначки беруться з вигляду застосунку (`[X]`, `(•)` або рамки). Кластер, нижчий за кількість своїх елементів, продовжується в другій колонці.

Селектор типу збігається за назвою класу по всій ієрархії, тож `Cluster::item:disabled` уже робить сірими елементи, які не можна вибрати; кольори кластер задає сам, тут — кольорами кластерів діалогу:

```nss
Picks                   { fg: $dialog-cluster-normal-fg; bg: $dialog-cluster-normal-bg }
Picks::item:selected    { fg: $dialog-cluster-selected-fg; bg: $dialog-cluster-selected-bg }
Picks::shortcut         { fg: $dialog-cluster-shortcut-fg }
```

Якщо натомість створити підклас `CheckBoxes`, ви успадкуєте й його вигляд.

## Що перевизначає підклас

| Метод | Відповідь базового класу | Що вирішує |
|---|---|---|
| `chosen(index)` | `False` | Чи ввімкнено елемент. |
| `toggle(index)` | нічого | Що роблять Space, клацання або літера елемента. |
| `mark_index(index)` | `1`, якщо вибрано, інакше `0` | Яку з п'яти позначок він показує: `[ ]`, `[X]`, `[?]`, `( )`, `(•)`. |
| `mark_states(index)` | `{"checked": chosen}` | Стани, за якими стилізується частина `::mark`. |
| `item_enabled(index)` | його біт у `enable_mask` | Чи можна його вибрати. |

## Властивості

| Властивість | Типово | Що це |
|---|---|---|
| `items` | `[]` | Надписи, кожен із необов'язковим `~letter~`. |
| `value` | `0` | Що вибрано; що це означає, вирішує підклас (біт на елемент, індекс). |
| `sel` | `0` | На якому елементі клавіатура. Переміщення — це ще не вибір. |
| `enable_mask` | `-1` | Біт на елемент: скинутий біт робить елемент недоступним. |
| `tooltips` | `[]` | По одній на елемент, у відповідності до `items`; `""` повертається до `tooltip` кластера. |
| `look` (стиль) | `auto` | Позначки: `auto` іде за застосунком, або набір за назвою. |

Частини: `::item`, `::mark` і `::shortcut`, зі станами `:selected` (елемент клавіатури, коли кластер у фокусі) і `:disabled`. Клавіші: Up/Down переміщують, Left/Right переміщують на колонку, Home/End, Space перемикає.

## Див. також

- [`Cluster` у довіднику бібліотеки](../../../reference/navml/widgets/dialog/cluster/cluster.md#cluster)
- [CheckBoxes](check-boxes.md) і [RadioButtons](radio-buttons.md), два кластери бібліотеки
- [Control](control.md), його базовий клас
