<!-- source: 312ba75240ee -->
# Cluster

То общее, что есть у столбца [флажков](check-boxes.md) и столбца [переключателей](radio-buttons.md), — `TCluster` из
Turbo Vision: [Control](control.md), который сам рисует свои пункты, каждый — подпись с отметкой перед ней, ходит между
ними стрелками и откликается на букву каждого пункта. Создайте подкласс для выбора с собственным правилом: что
показывает отметка пункта и что с ним делает Space — вот и вся разница между подклассами.

![Диалог, в котором можно выбрать две начинки из пяти; когда выбраны две, остальные серые](../../en/widgets/shots/cluster.svg)

## В разметке

Подкласс, написанный на Python, ставится в разметку так же, как кластеры библиотеки, а его `items` переводятся так же,
как у них:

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

Импортируйте на его место собственный класс (`from myapp.picks import Picks`), как только он окажется в отдельном
модуле.

## На Python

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

Остальное делает базовый класс: стрелки проходят мимо серого пункта, щелчок или буква его не выбирают, а отметки берутся
из оформления приложения (`[X]`, `(•)` или квадратики). Кластер, который ниже своих пунктов, продолжается во втором
столбце.

Селектор типа сопоставляется по имени класса по всей иерархии, так что `Cluster::item:disabled` уже делает серыми
пункты, которые нельзя выбрать; цвета самого кластера задаёт он сам, здесь — цветами кластеров диалога:

```nss
Picks                   { fg: $dialog-cluster-normal-fg; bg: $dialog-cluster-normal-bg }
Picks::item:selected    { fg: $dialog-cluster-selected-fg; bg: $dialog-cluster-selected-bg }
Picks::shortcut         { fg: $dialog-cluster-shortcut-fg }
```

Создайте подкласс от `CheckBoxes`, и вы унаследуете ещё и его вид.

## Что переопределяет подкласс

| Метод | Ответ базового класса | Что решает |
|---|---|---|
| `chosen(index)` | `False` | Включён ли пункт. |
| `toggle(index)` | ничего | Что делают Space, щелчок или буква пункта. |
| `mark_index(index)` | `1`, если выбран, иначе `0` | Какую из пяти отметок он показывает: `[ ]`, `[X]`, `[?]`, `( )`, `(•)`. |
| `mark_states(index)` | `{"checked": chosen}` | Состояния, по которым оформляется часть `::mark`. |
| `item_enabled(index)` | его бит в `enable_mask` | Можно ли его выбрать. |

## Свойства

| Свойство | По умолчанию | Что это |
|---|---|---|
| `items` | `[]` | Подписи, у каждой — необязательная `~letter~`. |
| `value` | `0` | Что выбрано; смысл задаёт подкласс (бит на пункт, индекс). |
| `sel` | `0` | На каком пункте клавиатура. Перемещение — это ещё не выбор. |
| `enable_mask` | `-1` | По биту на пункт: сброшенный бит делает пункт серым. |
| `tooltips` | `[]` | По одной на пункт, в лад с `items`; при `""` используется `tooltip` кластера. |
| `look` (стиль) | `auto` | Отметки: `auto` следует приложению, иначе набор по имени. |

Части: `::item`, `::mark` и `::shortcut`, с `:selected` (пункт клавиатуры, пока у кластера фокус) и `:disabled`.
Клавиши: Up/Down перемещают, Left/Right переходят на столбец, Home/End, Space переключает.

## См. также

- [`Cluster` в справочнике по библиотеке](../../../reference/navml/widgets/dialog/cluster/cluster.md#cluster)
- [CheckBoxes](check-boxes.md) и [RadioButtons](radio-buttons.md), два кластера библиотеки
- [Control](control.md), его базовый класс
