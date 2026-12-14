<!-- source: 312ba75240ee -->
# Cluster

Apa yang dikongsi oleh satu lajur [kotak semak](check-boxes.md) dan satu lajur [butang radio](radio-buttons.md), iaitu `TCluster` Turbo Vision: sebuah [Control](control.md) yang melukis item-itemnya sendiri, setiap satu kapsyen dengan tanda di hadapannya, bergerak antara item dengan anak panah dan menjawab huruf setiap item. Buat subkelasnya untuk pilihan yang mempunyai peraturan sendiri; apa yang ditunjukkan oleh tanda sesuatu item dan apa yang dilakukan oleh Space kepadanya ialah satu-satunya perbezaan subkelas itu.

![Kotak dialog yang membenarkan dua daripada lima topping dipilih; apabila dua sudah dipilih, yang lain dikelabukan](../../en/widgets/shots/cluster.svg)

## Dalam penanda

Subkelas yang ditulis dalam Python diletakkan dalam penanda seperti cluster pustaka, dengan `items` diterjemahkan sebagaimana milik mereka:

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

Import kelas anda sendiri di tempatnya (`from myapp.picks import Picks`) setelah ia berada dalam modulnya sendiri.

## Dalam Python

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

Kelas asas melakukan selebihnya: anak panah melangkau item yang dikelabukan, klik atau huruf tidak memilihnya, dan tanda-tandanya datang daripada rupa aplikasi (`[X]`, `(•)`, atau kotak). Cluster yang lebih pendek daripada item-itemnya bersambung ke lajur kedua.

Pemilih jenis memadankan nama kelas merentasi seluruh hierarki, jadi `Cluster::item:disabled` sudah pun mengelabukan item yang tidak boleh dipilihnya; warnanya terpulang kepadanya untuk diberikan, di sini dalam warna cluster kotak dialog:

```nss
Picks                   { fg: $dialog-cluster-normal-fg; bg: $dialog-cluster-normal-bg }
Picks::item:selected    { fg: $dialog-cluster-selected-fg; bg: $dialog-cluster-selected-bg }
Picks::shortcut         { fg: $dialog-cluster-shortcut-fg }
```

Buat subkelas `CheckBoxes` sebagai gantinya dan anda mewarisi rupanya juga.

## Apa yang diganti (override) oleh subkelas

| Kaedah | Jawapan kelas asas | Apa yang diputuskannya |
|---|---|---|
| `chosen(index)` | `False` | Sama ada item itu hidup. |
| `toggle(index)` | tiada | Apa yang dilakukan oleh Space, klik atau huruf item itu. |
| `mark_index(index)` | `1` jika dipilih, jika tidak `0` | Yang mana satu daripada lima tanda yang ditunjukkannya: `[ ]`, `[X]`, `[?]`, `( )`, `(•)`. |
| `mark_states(index)` | `{"checked": chosen}` | Keadaan yang menentukan gaya bahagian `::mark`. |
| `item_enabled(index)` | bit `enable_mask` miliknya | Sama ada ia boleh dipilih. |

## Sifat

| Sifat | Lalai | Maksudnya |
|---|---|---|
| `items` | `[]` | Kapsyen-kapsyen, setiap satu dengan `~letter~` pilihan. |
| `value` | `0` | Apa yang dipilih; maknanya ditentukan oleh subkelas (satu bit bagi setiap item, satu indeks). |
| `sel` | `0` | Item tempat papan kekunci berada. Menggerakkannya bukan memilih. |
| `enable_mask` | `-1` | Satu bit bagi setiap item: bit yang dikosongkan mengelabukannya. |
| `tooltips` | `[]` | Satu bagi setiap item, seiring dengan `items`; `""` kembali kepada `tooltip` cluster itu. |
| `look` (gaya) | `auto` | Tanda-tandanya: `auto` mengikut aplikasi, atau satu set mengikut nama. |

Bahagian: `::item`, `::mark` dan `::shortcut`, dengan `:selected` (item papan kekunci semasa difokuskan) dan `:disabled`. Kekunci: Up/Down bergerak, Left/Right bergerak satu lajur, Home/End, Space menogol.

## Lihat juga

- [`Cluster` dalam rujukan pustaka](../../../reference/navml/widgets/dialog/cluster/cluster.md#cluster)
- [CheckBoxes](check-boxes.md) dan [RadioButtons](radio-buttons.md), dua milik pustaka
- [Control](control.md), kelas asasnya
