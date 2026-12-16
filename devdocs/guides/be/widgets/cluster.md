<!-- source: 312ba75240ee -->
# Cluster

Тое агульнае, што маюць слупок [сцяжкоў](check-boxes.md) і слупок [пераключальнікаў](radio-buttons.md), —
`TCluster` з Turbo Vision: [Control](control.md), які сам малюе свае пункты, кожны — подпіс з адзнакай перад ім,
перамяшчаецца па іх стрэлкамі і адказвае на літару кожнага пункта. Стварайце яго падклас для выбару з уласным
правілам; тое, што паказвае адзнака пункта і што з ім робіць Space, — гэта ўся розніца паміж падкласамі.

![Дыялог, у якім можна выбраць два з пяці інгрэдыентаў; калі выбраны два, астатнія шэрыя](../../en/widgets/shots/cluster.svg)

## У разметцы

Падклас, напісаны на Python, змяшчаецца ў разметцы так, як і кластары бібліятэкі, а `items` перакладаюцца так, як у
іх:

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

Калі ваш клас ляжыць ва ўласным модулі, імпартуйце яго замест гэтага (`from myapp.picks import Picks`).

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

Астатняе робіць базавы клас: стрэлкі абмінаюць шэры пункт, пстрычка або літара не выбіраюць яго, а адзнакі бяруцца з
выгляду праграмы (`[X]`, `(•)` або квадрацікі). Кластар, у якім радкоў менш, чым пунктаў, працягваецца ў другім
слупку.

Селектар тыпу супадае па імені класа па ўсёй іерархіі, таму `Cluster::item:disabled` ужо робіць шэрымі пункты, якія
нельга выбраць; свае колеры ён задае сам, тут — колерамі кластараў дыялогу:

```nss
Picks                   { fg: $dialog-cluster-normal-fg; bg: $dialog-cluster-normal-bg }
Picks::item:selected    { fg: $dialog-cluster-selected-fg; bg: $dialog-cluster-selected-bg }
Picks::shortcut         { fg: $dialog-cluster-shortcut-fg }
```

Стварыце замест гэтага падклас `CheckBoxes`, і вы атрымаеце ў спадчыну яшчэ і яго выгляд.

## Што перавызначае падклас

| Метад | Адказ базавага класа | Што ён вырашае |
|---|---|---|
| `chosen(index)` | `False` | Ці ўключаны пункт. |
| `toggle(index)` | нічога | Што робяць Space, пстрычка або літара пункта. |
| `mark_index(index)` | `1`, калі выбраны, інакш `0` | Якую з пяці адзнак ён паказвае: `[ ]`, `[X]`, `[?]`, `( )`, `(•)`. |
| `mark_states(index)` | `{"checked": chosen}` | Станы, па якіх стылізуецца частка `::mark`. |
| `item_enabled(index)` | яго біт у `enable_mask` | Ці можна яго выбраць. |

## Уласцівасці

| Уласцівасць | Па змаўчанні | Што гэта |
|---|---|---|
| `items` | `[]` | Подпісы, кожны з неабавязковай літарай `~letter~`. |
| `value` | `0` | Што выбрана; што гэта значыць, вырашае падклас (біт на пункт, індэкс). |
| `sel` | `0` | На якім пункце знаходзіцца клавіятура. Перамясціць яе — яшчэ не выбраць. |
| `enable_mask` | `-1` | Біт на пункт: скінуты біт робіць пункт шэрым. |
| `tooltips` | `[]` | Па адной на пункт, у адпаведнасці з `items`; `""` азначае падказку `tooltip` самога кластара. |
| `look` (стыль) | `auto` | Адзнакі: `auto` ідзе за праграмай, або набор па імені. |

Часткі: `::item`, `::mark` і `::shortcut`, са станамі `:selected` (пункт клавіятуры, пакуль кластар у фокусе) і
`:disabled`. Клавішы: Up/Down перамяшчаюць, Left/Right перамяшчаюць на слупок, Home/End, Space пераключае.

## Глядзіце таксама

- [`Cluster` у даведніку па бібліятэцы](../../../reference/navml/widgets/dialog/cluster/cluster.md#cluster)
- [CheckBoxes](check-boxes.md) і [RadioButtons](radio-buttons.md), два кластары бібліятэкі
- [Control](control.md), яго базавы клас
