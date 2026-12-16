<!-- source: 312ba75240ee -->
# Cluster

[Желекчелер](check-boxes.md) мамычасы менен [өчүргүчтөр](radio-buttons.md) мамычасынын жалпы бөлүгү, Turbo Vision'дун `TCluster` классы: өз пункттарын өзү тарткан [Control](control.md); ар бир пункт алдында белгиси бар аталыш. Ал пункттардын арасында жебелер менен жылат жана ар бир пункттун тамгасына жооп берет. Өз эрежеси бар тандоо үчүн андан туунду класс түзүңүз: пункттун белгиси эмнени көрсөтөрү жана Space ага эмне кыларынан туунду класстын бардык айырмасы турат.

![Беш кошумчанын экөөсүн тандоого болгон диалог; экөө тандалганда калгандары боз болуп калат](../../en/widgets/shots/cluster.svg)

## Белгилөөдө

Python'до жазылган туунду класс белгилөөгө китепкананын кластерлери сыяктуу коюлат, анын `items` тизмеси да алардыкы сыяктуу которулат:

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

Өз классыңыз өзүнчө модулга жайгашкандан кийин, анын ордуна аны импорттоңуз (`from myapp.picks import Picks`).

## Python'до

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

Калганын негизги класс кылат: жебелер боз пунктту аттап өтөт, чыкылдатуу же тамга аны тандабайт, белгилер болсо тиркеменин көрүнүшүнөн алынат (`[X]`, `(•)` же кутучалар). Пункттарынан кыска кластер экинчи мамычага уланат.

Типтин селектору класстын атын бүт иерархия боюнча салыштырат, ошондуктан `Cluster::item:disabled` ал ала албаган пункттарды буга чейин эле боз кылат; анын түстөрүн ал өзү берет, бул жерде диалогдун кластер түстөрү менен:

```nss
Picks                   { fg: $dialog-cluster-normal-fg; bg: $dialog-cluster-normal-bg }
Picks::item:selected    { fg: $dialog-cluster-selected-fg; bg: $dialog-cluster-selected-bg }
Picks::shortcut         { fg: $dialog-cluster-shortcut-fg }
```

Анын ордуна `CheckBoxes` классынан туунду класс түзсөңүз, анын көрүнүшү да мурасталат.

## Туунду класс эмнени кайра аныктайт

| Метод | Негизги класстын жообу | Эмнени чечет |
|---|---|---|
| `chosen(index)` | `False` | Пункт күйгүзүлгөнбү. |
| `toggle(index)` | эч нерсе | Space, чыкылдатуу же пункттун тамгасы эмне кылат. |
| `mark_index(index)` | тандалса `1`, болбосо `0` | Беш белгинин кайсынысын көрсөтөт: `[ ]`, `[X]`, `[?]`, `( )`, `(•)`. |
| `mark_states(index)` | `{"checked": chosen}` | `::mark` бөлүгүнүн стили кайсы абалдар боюнча берилет. |
| `item_enabled(index)` | анын `enable_mask` биті | Аны тандоого болобу. |

## Касиеттер

| Касиет | Демейки | Эмне |
|---|---|---|
| `items` | `[]` | Аталыштар, ар биринде кошумча `~тамга~` болушу мүмкүн. |
| `value` | `0` | Эмне тандалганы; анын маанисин туунду класс аныктайт (пунктка бир бит, индекс). |
| `sel` | `0` | Клавиатура кайсы пунктта турат. Аны жылдыруу тандоо эмес. |
| `enable_mask` | `-1` | Пунктка бир бит: тазаланган бит аны боз кылат. |
| `tooltips` | `[]` | Пунктка бирден, `items` менен катар; `""` кластердин `tooltip` касиетине кайтат. |
| `look` (стиль) | `auto` | Белгилер: `auto` тиркемеге ылайык, же аты менен берилген топтом. |

Бөлүктөр: `::item`, `::mark` жана `::shortcut`, `:selected` (фокус турганда клавиатуранын пункту) жана `:disabled` менен. Баскычтар: Up/Down жылдырат, Left/Right мамычага жылдырат, Home/End, Space которуштурат.

## Ошондой эле караңыз

- [`Cluster` китепкананын маалымдамасында](../../../reference/navml/widgets/dialog/cluster/cluster.md#cluster)
- [CheckBoxes](check-boxes.md) жана [RadioButtons](radio-buttons.md), китепканадагы эки кластер
- [Control](control.md), анын негизги классы
