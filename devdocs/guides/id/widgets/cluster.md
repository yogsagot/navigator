<!-- source: 312ba75240ee -->
# Cluster

Kesamaan antara sekolom [kotak centang](check-boxes.md) dan sekolom [tombol radio](radio-buttons.md), `TCluster`
milik Turbo Vision: sebuah [Control](control.md) yang menggambar butir-butirnya sendiri, masing-masing keterangan
dengan tanda di depannya, berpindah di antaranya dengan tombol panah, dan menjawab huruf setiap butir. Buat subkelasnya
untuk pilihan dengan aturan tersendiri; apa yang ditunjukkan tanda sebuah butir dan apa yang dilakukan Space
terhadapnya adalah seluruh perbedaan subkelas.

![Kotak dialog tempat dua dari lima topping dapat dipilih; setelah dua dipilih, sisanya menjadi kelabu](../../en/widgets/shots/cluster.svg)

## Dalam markup

Subkelas yang ditulis dalam Python ditempatkan dalam markup seperti cluster milik pustaka, dengan `items`
diterjemahkan seperti milik mereka:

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

Impor kelas Anda sendiri sebagai gantinya (`from myapp.picks import Picks`) setelah kelas itu berada dalam modulnya
sendiri.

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

Kelas dasar mengerjakan sisanya: tombol panah melewati butir yang kelabu, klik atau huruf tidak memilihnya, dan
tandanya berasal dari tampilan aplikasi (`[X]`, `(•)`, atau kotak). Cluster yang lebih pendek daripada butir-butirnya
berlanjut ke kolom kedua.

Selektor tipe mencocokkan nama kelas di seluruh hierarki, sehingga `Cluster::item:disabled` sudah membuat kelabu
butir yang tidak dapat diambilnya; warnanya sendiri harus diberikan, di sini dengan warna cluster kotak dialog:

```nss
Picks                   { fg: $dialog-cluster-normal-fg; bg: $dialog-cluster-normal-bg }
Picks::item:selected    { fg: $dialog-cluster-selected-fg; bg: $dialog-cluster-selected-bg }
Picks::shortcut         { fg: $dialog-cluster-shortcut-fg }
```

Buat subkelas `CheckBoxes` sebagai gantinya, maka Anda juga mewarisi tampilannya.

## Yang ditimpa (override) oleh subkelas

| Metode | Jawaban kelas dasar | Yang diputuskannya |
|---|---|---|
| `chosen(index)` | `False` | Apakah butir itu aktif. |
| `toggle(index)` | tidak ada | Apa yang dilakukan Space, klik atau huruf butir itu. |
| `mark_index(index)` | `1` jika dipilih, selain itu `0` | Yang mana dari lima tanda yang ditampilkannya: `[ ]`, `[X]`, `[?]`, `( )`, `(•)`. |
| `mark_states(index)` | `{"checked": chosen}` | Keadaan yang menentukan gaya bagian `::mark`. |
| `item_enabled(index)` | bit `enable_mask`-nya | Apakah butir itu dapat dipilih. |

## Properti

| Properti | Bawaan | Artinya |
|---|---|---|
| `items` | `[]` | Keterangan-keterangannya, masing-masing dengan `~letter~` opsional. |
| `value` | `0` | Apa yang dipilih; maknanya ditentukan subkelas (satu bit per butir, sebuah indeks). |
| `sel` | `0` | Butir tempat papan ketik berada. Memindahkannya bukan memilih. |
| `enable_mask` | `-1` | Satu bit per butir: bit yang kosong membuatnya kelabu. |
| `tooltips` | `[]` | Satu per butir, seiring dengan `items`; `""` kembali ke `tooltip` milik cluster. |
| `look` (gaya) | `auto` | Tandanya: `auto` mengikuti aplikasi, atau satu set menurut nama. |

Bagian: `::item`, `::mark` dan `::shortcut`, dengan `:selected` (butir papan ketik saat terfokus) dan `:disabled`.
Tombol: Up/Down berpindah, Left/Right berpindah satu kolom, Home/End, Space mengubah centang.

## Lihat juga

- [`Cluster` di referensi pustaka](../../../reference/navml/widgets/dialog/cluster/cluster.md#cluster)
- [CheckBoxes](check-boxes.md) dan [RadioButtons](radio-buttons.md), dua milik pustaka
- [Control](control.md), kelas dasarnya
