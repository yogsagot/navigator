<!-- source: 312ba75240ee -->
# Cluster

Он чи сутуни [қуттиҳои интихоб](check-boxes.md) ва сутуни [тугмаҳои радио](radio-buttons.md) муштарак доранд,
`TCluster`-и Turbo Vision: [Control](control.md)-е, ки бандҳои худро худаш мекашад, ҳар яке навиштаҷот бо нишона дар
пеш, бо тирҳо байни онҳо ҳаракат мекунад ва ба ҳарфи ҳар банд ҷавоб медиҳад. Барои интихобе, ки қоидаи худро дорад,
аз он зерсинф созед; он чи нишонаи банд нишон медиҳад ва он чи Space бо банд мекунад, тамоми фарқи зерсинф аст.

![Равзанаи гуфтугӯ, ки дар он аз панҷ илова дутоашро интихоб кардан мумкин аст; вақте ки ду интихоб шудаанд, боқимонда хира мешаванд](../../en/widgets/shots/cluster.svg)

## Дар нишонагузорӣ

Зерсинфе, ки дар Python навишта шудааст, дар нишонагузорӣ мисли кластерҳои китобхона ҷойгир карда мешавад ва
`items`-и он мисли онҳо тарҷума мешаванд:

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

Вақте ки синфи худатон дар модули алоҳида ҷой гирифт, онро ба ҷои он ворид кунед (`from myapp.picks import Picks`).

## Дар Python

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

Боқимондаро синфи асосӣ иҷро мекунад: тирҳо аз болои банди хира мегузаранд, зер кардан ё ҳарф онро интихоб
намекунад, ва нишонаҳо аз намуди барнома меоянд (`[X]`, `(•)` ё қуттиҳо). Кластере, ки аз бандҳояш кӯтоҳтар аст, дар
сутуни дуюм идома меёбад.

Селектори навъ аз рӯи номи синф дар тамоми зинанизоми синфҳо мувофиқат мекунад, бинобар ин `Cluster::item:disabled`
бандҳоеро, ки интихоб карда намешаванд, аллакай хира мекунад; рангҳояшро бошад, худаш медиҳад, дар ин ҷо бо рангҳои
кластери равзанаи гуфтугӯ:

```nss
Picks                   { fg: $dialog-cluster-normal-fg; bg: $dialog-cluster-normal-bg }
Picks::item:selected    { fg: $dialog-cluster-selected-fg; bg: $dialog-cluster-selected-bg }
Picks::shortcut         { fg: $dialog-cluster-shortcut-fg }
```

Агар ба ҷояш аз `CheckBoxes` зерсинф созед, намуди онро низ мерос мегиред.

## Зерсинф чиро аз нав муайян мекунад

| Метод | Ҷавоби синфи асосӣ | Чиро ҳал мекунад |
|---|---|---|
| `chosen(index)` | `False` | Оё банд фаъол аст. |
| `toggle(index)` | ҳеҷ чиз | Space, зер кардан ё ҳарфи банд чӣ мекунад. |
| `mark_index(index)` | `1` агар интихоб шуда бошад, вагарна `0` | Кадоме аз панҷ нишонаро нишон медиҳад: `[ ]`, `[X]`, `[?]`, `( )`, `(•)`. |
| `mark_states(index)` | `{"checked": chosen}` | Ҳолатҳое, ки қисми `::mark` аз рӯи онҳо услуб мегирад. |
| `item_enabled(index)` | бити он дар `enable_mask` | Оё онро интихоб кардан мумкин аст. |

## Хосиятҳо

| Хосият | Пешфарз | Чист |
|---|---|---|
| `items` | `[]` | Навиштаҷотҳо, ҳар яке бо `~letter~`-и ихтиёрӣ. |
| `value` | `0` | Он чи интихоб шудааст; маънояш ба зерсинф вобаста аст (як бит барои ҳар банд, индекс). |
| `sel` | `0` | Клавиатура дар кадом банд аст. Ҷойивазкунии он интихоб кардан нест. |
| `enable_mask` | `-1` | Як бит барои ҳар банд: бити тозашуда бандро хира мекунад. |
| `tooltips` | `[]` | Яке барои ҳар банд, мувофиқ ба `items`; `""` ба `tooltip`-и кластер бармегардад. |
| `look` (услуб) | `auto` | Нишонаҳо: `auto` аз паи барнома меравад, ё маҷмӯае бо номаш. |

Қисмҳо: `::item`, `::mark` ва `::shortcut`, бо `:selected` (банди клавиатура ҳангоми фокус) ва `:disabled`. Тугмаҳо:
Up/Down ҳаракат медиҳанд, Left/Right як сутун ҳаракат медиҳанд, Home/End, Space ҳолатро иваз мекунад.

## Инчунин нигаред

- [`Cluster` дар маълумотномаи китобхона](../../../reference/navml/widgets/dialog/cluster/cluster.md#cluster)
- [CheckBoxes](check-boxes.md) ва [RadioButtons](radio-buttons.md), дуи онҳо дар китобхона
- [Control](control.md), синфи асосии он
