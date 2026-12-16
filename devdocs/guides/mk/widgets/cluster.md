<!-- source: 312ba75240ee -->
# Cluster

Она што заедничко го имаат колона [полиња за избор](check-boxes.md) и колона [радио копчиња](radio-buttons.md),
`TCluster` на Turbo Vision: [Control](control.md) што сама ги црта своите ставки, секоја натпис со ознака пред него,
се движи меѓу нив со стрелките и одговара на буквата на секоја ставка. Направете подкласа за избор со сопствено
правило; она што го покажува ознаката на ставката и она што Space ѝ го прави се целата разлика на подкласата.

![Дијалог во кој може да се изберат два од пет додатоци; со два избрани, останатите се сиви](../../en/widgets/shots/cluster.svg)

## Во јазикот за означување

Подкласа напишана во Python се поставува во јазикот за означување како кластерите од библиотеката, а нејзините
`items` се преведуваат како нивните:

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

Увезете ја сопствената класа на местото на `CheckBoxes` (`from myapp.picks import Picks`) штом таа ќе биде во свој модул.

## Во Python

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

Основната класа го прави останатото: стрелките ја прескокнуваат сивата ставка, клик или буква не ја избира, а
ознаките доаѓаат од изгледот на апликацијата (`[X]`, `(•)` или кутии). Кластерот пократок од своите ставки
продолжува во втора колона.

Селекторот по тип се совпаѓа по името на класата низ целата хиерархија, па `Cluster::item:disabled` веќе ги прави
сиви ставките што не може да ги избере; боите сам ги дава, тука во боите за кластер на дијалогот:

```nss
Picks                   { fg: $dialog-cluster-normal-fg; bg: $dialog-cluster-normal-bg }
Picks::item:selected    { fg: $dialog-cluster-selected-fg; bg: $dialog-cluster-selected-bg }
Picks::shortcut         { fg: $dialog-cluster-shortcut-fg }
```

Ако наместо тоа направите подкласа од `CheckBoxes`, го наследувате и нејзиниот изглед.

## Што препокрива подкласата

| Метод | Одговорот на основната класа | Што одлучува |
|---|---|---|
| `chosen(index)` | `False` | Дали ставката е вклучена. |
| `toggle(index)` | ништо | Што прават Space, клик или буквата на ставката. |
| `mark_index(index)` | `1` ако е избрана, инаку `0` | Која од петте ознаки ја покажува: `[ ]`, `[X]`, `[?]`, `( )`, `(•)`. |
| `mark_states(index)` | `{"checked": chosen}` | Состојбите според кои се стилизира делот `::mark`. |
| `item_enabled(index)` | нејзиниот бит во `enable_mask` | Дали може да се избере. |

## Својства

| Својство | Основно | Што е |
|---|---|---|
| `items` | `[]` | Натписите, секој со необврзна `~letter~`. |
| `value` | `0` | Она што е избрано; неговото значење го одредува подкласата (по еден бит за ставка, индекс). |
| `sel` | `0` | На која ставка е тастатурата. Поместувањето не е избирање. |
| `enable_mask` | `-1` | По еден бит за ставка: исчистен бит ја прави сива. |
| `tooltips` | `[]` | По еден за ставка, во чекор со `items`; `""` се враќа на `tooltip` на кластерот. |
| `look` (стил) | `auto` | Ознаките: `auto` ја следи апликацијата, или збир по име. |

Делови: `::item`, `::mark` и `::shortcut`, со `:selected` (ставката на тастатурата додека е во фокус) и `:disabled`.
Тастери: Up/Down поместуваат, Left/Right поместуваат за колона, Home/End, Space вклучува и исклучува.

## Видете исто така

- [`Cluster` во референцата за библиотеката](../../../reference/navml/widgets/dialog/cluster/cluster.md#cluster)
- [CheckBoxes](check-boxes.md) и [RadioButtons](radio-buttons.md), двата од библиотеката
- [Control](control.md), неговата основна класа
