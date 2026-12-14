<!-- source: 312ba75240ee -->
# Cluster

Оно што колона [поља за потврду](check-boxes.md) и колона [радио дугмади](radio-buttons.md) имају заједничко,
Turbo Vision-ов `TCluster`: [Control](control.md) који сам исцртава своје ставке, сваку као натпис са ознаком
испред, креће се међу њима стрелицама и одазива се на слово сваке ставке. Направите поткласу за избор са сопственим
правилом; шта ознака ставке приказује и шта Space ради с њом је сва разлика поткласе.

![Дијалог у коме се могу изабрати два прелива од пет; када су два изабрана, остали су засивљени](../../en/widgets/shots/cluster.svg)

## У означавању

Поткласа написана у Python-у поставља се у означавање као и кластери библиотеке, а `items` се преводе као и
њихови:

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

Увезите сопствену класу на њено место (`from myapp.picks import Picks`) када буде у сопственом модулу.

## У Python-у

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

Основна класа ради остало: стрелице прескачу засивљену ставку, клик или слово је не узимају, а ознаке долазе из
изгледа апликације (`[X]`, `(•)` или кућице). Кластер нижи од броја својих ставки наставља се у другу колону.

Селектор типа поклапа по имену класе кроз целу хијерархију, па `Cluster::item:disabled` већ засивљује ставке које
не може да узме; боје су његове да их да, овде у бојама кластера дијалога:

```nss
Picks                   { fg: $dialog-cluster-normal-fg; bg: $dialog-cluster-normal-bg }
Picks::item:selected    { fg: $dialog-cluster-selected-fg; bg: $dialog-cluster-selected-bg }
Picks::shortcut         { fg: $dialog-cluster-shortcut-fg }
```

Направите уместо тога поткласу од `CheckBoxes` и наследићете и њен изглед.

## Шта поткласа преклапа

| Метода | Одговор основне класе | Шта одлучује |
|---|---|---|
| `chosen(index)` | `False` | Да ли је ставка укључена. |
| `toggle(index)` | ништа | Шта раде Space, клик или слово ставке. |
| `mark_index(index)` | `1` ако је изабрана, иначе `0` | Коју од пет ознака приказује: `[ ]`, `[X]`, `[?]`, `( )`, `(•)`. |
| `mark_states(index)` | `{"checked": chosen}` | Стања по којима се стилизује део `::mark`. |
| `item_enabled(index)` | њен бит у `enable_mask` | Да ли може да се изабере. |

## Својства

| Својство | Подразумевано | Шта је |
|---|---|---|
| `items` | `[]` | Натписи, сваки са необавезним `~letter~`. |
| `value` | `0` | Шта је изабрано; значење одређује поткласа (бит по ставци, индекс). |
| `sel` | `0` | На којој је ставци тастатура. Померање није бирање. |
| `enable_mask` | `-1` | Бит по ставци: обрисан бит је засивљује. |
| `tooltips` | `[]` | Један по ставци, усклађено са `items`; `""` прелази на `tooltip` кластера. |
| `look` (стил) | `auto` | Ознаке: `auto` прати апликацију, или скуп по имену. |

Делови: `::item`, `::mark` и `::shortcut`, са `:selected` (ставка тастатуре док има фокус) и `:disabled`.
Тастери: Up/Down померају, Left/Right померају за колону, Home/End, Space укључује и искључује.

## Видети такође

- [`Cluster` у референтном приручнику библиотеке](../../../reference/navml/widgets/dialog/cluster/cluster.md#cluster)
- [CheckBoxes](check-boxes.md) и [RadioButtons](radio-buttons.md), два кластера библиотеке
- [Control](control.md), његова основна класа
