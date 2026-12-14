<!-- source: 312ba75240ee -->
# Cluster

Общото между колона от [квадратчета за отметка](check-boxes.md) и колона от [радио бутони](radio-buttons.md),
`TCluster` на Turbo Vision: [Control](control.md), която сама рисува елементите си (всеки е надпис със знак отпред),
движи се между тях със стрелките и отговаря на буквата на всеки елемент. Наследете го за избор със собствено правило;
какво показва знакът на елемента и какво му прави Space е цялата разлика на подкласа.

![Диалогов прозорец, в който могат да се изберат две от пет добавки; при две избрани останалите са неактивни](../../en/widgets/shots/cluster.svg)

## В маркирането

Подклас, написан на Python, се поставя в маркирането като клъстерите на библиотеката, а `items` се превежда като
техните:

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

Импортирайте собствения си клас на негово място (`from myapp.picks import Picks`), след като е в отделен модул.

## В Python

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

Базовият клас върши останалото: стрелките прескачат неактивен елемент, щракване или буква не го избират, а знаците
идват от външния вид на приложението (`[X]`, `(•)` или кутийки). Клъстер, по-нисък от елементите си, продължава във
втора колона.

Селекторът по тип съвпада по име на клас в цялата йерархия, така че `Cluster::item:disabled` вече прави неактивни
елементите, които не може да приеме; цветовете му са негови за задаване, тук в цветовете за клъстер на диалоговия
прозорец:

```nss
Picks                   { fg: $dialog-cluster-normal-fg; bg: $dialog-cluster-normal-bg }
Picks::item:selected    { fg: $dialog-cluster-selected-fg; bg: $dialog-cluster-selected-bg }
Picks::shortcut         { fg: $dialog-cluster-shortcut-fg }
```

Ако вместо това наследите `CheckBoxes`, наследявате и външния му вид.

## Какво предефинира подкласът

| Метод | Отговорът на базовия клас | Какво решава |
|---|---|---|
| `chosen(index)` | `False` | Дали елементът е включен. |
| `toggle(index)` | нищо | Какво прави Space, щракване или буквата на елемента. |
| `mark_index(index)` | `1` ако е избран, иначе `0` | Кой от петте знака показва: `[ ]`, `[X]`, `[?]`, `( )`, `(•)`. |
| `mark_states(index)` | `{"checked": chosen}` | Състоянията, по които се стилизира частта `::mark`. |
| `item_enabled(index)` | неговият бит в `enable_mask` | Дали може да бъде избран. |

## Свойства

| Свойство | По подразбиране | Какво е |
|---|---|---|
| `items` | `[]` | Надписите, всеки с незадължителна `~буква~`. |
| `value` | `0` | Какво е избрано; значението му е на подкласа (по бит на елемент, индекс). |
| `sel` | `0` | На кой елемент е клавиатурата. Преместването ѝ не е избиране. |
| `enable_mask` | `-1` | По бит на елемент: изчистен бит го прави неактивен. |
| `tooltips` | `[]` | По една на елемент, в съответствие с `items`; `""` се връща към `tooltip` на клъстера. |
| `look` (стил) | `auto` | Знаците: `auto` следва приложението, или набор по име. |

Части: `::item`, `::mark` и `::shortcut`, с `:selected` (елементът на клавиатурата, докато има фокус) и `:disabled`.
Клавиши: Up/Down местят, Left/Right местят с колона, Home/End, Space превключва.

## Вижте също

- [`Cluster` в справочника на библиотеката](../../../reference/navml/widgets/dialog/cluster/cluster.md#cluster)
- [CheckBoxes](check-boxes.md) и [RadioButtons](radio-buttons.md), двата на библиотеката
- [Control](control.md), неговият базов клас
