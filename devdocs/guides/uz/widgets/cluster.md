<!-- source: 312ba75240ee -->
# Cluster

[Bayroqchalar](check-boxes.md) ustuni va [radio tugmalar](radio-buttons.md) ustunining umumiy tomoni, Turbo Vision
dagi `TCluster`: oʻz bandlarini oʻzi chizadigan, har biri oldida belgisi bor sarlavha boʻlgan, ular orasida
strelkalar bilan harakatlanadigan va har bir bandning harfiga javob beradigan [Control](control.md). Oʻz qoidasi
bor tanlov uchun undan quyi sinf yarating; band belgisi nimani koʻrsatishi va Space unga nima qilishi -- quyi
sinfning butun farqi shu.

![Beshta qoʻshimchadan ikkitasini tanlash mumkin boʻlgan muloqot oynasi; ikkitasi tanlangach, qolganlari kulrang](../../en/widgets/shots/cluster.svg)

## Belgilashda

Python da yozilgan quyi sinf belgilashga kutubxonaning guruhlari kabi joylashtiriladi, `items` ham ularniki kabi
tarjima qilinadi:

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

Sinfingiz alohida modulga koʻchgach, uning oʻrniga oʻz sinfingizni import qiling (`from myapp.picks import Picks`).

## Python da

<!-- shot: 40x14 -->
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

Qolganini asosiy sinf bajaradi: strelkalar kulrang bandni chetlab oʻtadi, bosish yoki harf uni tanlamaydi, belgilar
esa ilovaning koʻrinishidan olinadi (`[X]`, `(•)` yoki qutilar). Bandlaridan qisqaroq guruh ikkinchi ustunga
davom etadi.

Tur selektori butun ierarxiya boʻylab sinf nomi bilan mos keladi, shuning uchun `Cluster::item:disabled` u
tanlay olmaydigan bandlarni allaqachon kulrang qiladi; ranglarini esa uning oʻzi beradi, bu yerda muloqot oynasining
guruh ranglarida:

```nss
Picks                   { fg: $dialog-cluster-normal-fg; bg: $dialog-cluster-normal-bg }
Picks::item:selected    { fg: $dialog-cluster-selected-fg; bg: $dialog-cluster-selected-bg }
Picks::shortcut         { fg: $dialog-cluster-shortcut-fg }
```

Buning oʻrniga `CheckBoxes` dan quyi sinf yaratsangiz, uning koʻrinishini ham meros qilib olasiz.

## Quyi sinf nimani qayta belgilaydi

| Metod | Asosiy sinf javobi | Nimani hal qiladi |
|---|---|---|
| `chosen(index)` | `False` | Band yoqilganmi. |
| `toggle(index)` | hech narsa | Space, bosish yoki bandning harfi nima qiladi. |
| `mark_index(index)` | tanlangan boʻlsa `1`, aks holda `0` | Beshta belgidan qaysi biri koʻrsatiladi: `[ ]`, `[X]`, `[?]`, `( )`, `(•)`. |
| `mark_states(index)` | `{"checked": chosen}` | `::mark` qismi qaysi holatlar boʻyicha uslublanadi. |
| `item_enabled(index)` | uning `enable_mask` biti | Uni tanlash mumkinmi. |

## Xususiyatlar

| Xususiyat | Standart | Nima u |
|---|---|---|
| `items` | `[]` | Sarlavhalar, har biri ixtiyoriy `~letter~` bilan. |
| `value` | `0` | Nima tanlangan; maʼnosini quyi sinf belgilaydi (har bir bandga bir bit, indeks). |
| `sel` | `0` | Klaviatura qaysi bandda. Uni siljitish tanlash emas. |
| `enable_mask` | `-1` | Har bir bandga bir bit: tozalangan bit uni kulrang qiladi. |
| `tooltips` | `[]` | Har bir bandga bittadan, `items` bilan mos; `""` boʻlsa, guruhning `tooltip` i ishlatiladi. |
| `look` (uslub) | `auto` | Belgilar: `auto` ilovaga ergashadi, yoki nomi bilan toʻplam. |

Qismlar: `::item`, `::mark` va `::shortcut`, `:selected` (fokusda boʻlganda klaviatura turgan band) va `:disabled`
bilan. Tugmalar: Up/Down siljitadi, Left/Right ustunga siljitadi, Home/End, Space almashtiradi.

## Shuningdek qarang

- [`Cluster` kutubxona maʼlumotnomasida](../../../reference/navml/widgets/dialog/cluster/cluster.md#cluster)
- [CheckBoxes](check-boxes.md) va [RadioButtons](radio-buttons.md), kutubxonaning ikkitasi
- [Control](control.md), uning asosiy sinfi
