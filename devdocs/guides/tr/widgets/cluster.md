<!-- source: 312ba75240ee -->
# Cluster

Bir [onay kutuları](check-boxes.md) sütunuyla bir [seçenek düğmeleri](radio-buttons.md) sütununun ortak yanı, Turbo Vision'ın `TCluster`'ı: kendi öğelerini çizen, her biri önünde bir işaret bulunan bir başlık olan, aralarında oklarla dolaşan ve her öğenin harfine yanıt veren bir [Control](control.md). Kendine özgü bir kuralı olan bir seçim için ondan alt sınıf türetin; bir öğenin işaretinin ne gösterdiği ve Space'in ona ne yaptığı, alt sınıfın tüm farkıdır.

![Beş malzemeden ikisinin seçilebildiği bir iletişim kutusu; ikisi seçilince geri kalanlar soluklaşır](../../en/widgets/shots/cluster.svg)

## İşaretleme dilinde

Python'da yazılmış bir alt sınıf, işaretlemeye kütüphanenin küme denetimleri gibi yerleştirilir; `items` da onlarınki gibi çevrilir:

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

Kendi sınıfınız kendi modülüne taşındığında onu bunun yerine içe aktarın (`from myapp.picks import Picks`).

## Python'da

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

Gerisini temel sınıf yapar: oklar soluk bir öğenin üzerinden geçer, bir tıklama ya da harf onu seçmez ve işaretler uygulamanın görünümünden gelir (`[X]`, `(•)` ya da kutular). Öğelerinden kısa olan bir küme ikinci bir sütuna taşar.

Bir tür seçicisi sınıf adıyla bütün hiyerarşi üzerinden eşleşir, bu yüzden `Cluster::item:disabled` alınamayan öğeleri zaten soluklaştırır; renkleri ise kendisinin vereceği şeydir, burada iletişim kutusunun küme renkleriyle:

```nss
Picks                   { fg: $dialog-cluster-normal-fg; bg: $dialog-cluster-normal-bg }
Picks::item:selected    { fg: $dialog-cluster-selected-fg; bg: $dialog-cluster-selected-bg }
Picks::shortcut         { fg: $dialog-cluster-shortcut-fg }
```

Bunun yerine `CheckBoxes`'tan alt sınıf türetirseniz onun görünümünü de miras alırsınız.

## Alt sınıfın geçersiz kıldıkları

| Metot | Temel sınıfın yanıtı | Neye karar verir |
|---|---|---|
| `chosen(index)` | `False` | Öğenin seçili olup olmadığı. |
| `toggle(index)` | hiçbir şey | Space'in, bir tıklamanın ya da öğenin harfinin ne yaptığı. |
| `mark_index(index)` | seçiliyse `1`, değilse `0` | Beş işaretten hangisini gösterdiği: `[ ]`, `[X]`, `[?]`, `( )`, `(•)`. |
| `mark_states(index)` | `{"checked": chosen}` | `::mark` parçasının stilinin hangi durumlara göre verildiği. |
| `item_enabled(index)` | `enable_mask` biti | Seçilip seçilemeyeceği. |

## Özellikler

| Özellik | Varsayılan | Nedir |
|---|---|---|
| `items` | `[]` | Başlıklar; her biri isteğe bağlı bir `~letter~` ile. |
| `value` | `0` | Seçili olan; anlamı alt sınıfa aittir (öğe başına bir bit, bir indeks). |
| `sel` | `0` | Klavyenin hangi öğede olduğu. Onu taşımak seçmek değildir. |
| `enable_mask` | `-1` | Öğe başına bir bit: temizlenmiş bir bit öğeyi soluklaştırır. |
| `tooltips` | `[]` | Öğe başına bir tane, `items` ile aynı sırada; `""` kümenin `tooltip`'ine geri döner. |
| `look` (stil) | `auto` | İşaretler: `auto` uygulamayı izler, ya da adıyla bir takım. |

Parçalar: `::item`, `::mark` ve `::shortcut`; `:selected` (odaktayken klavyenin üzerinde olduğu öğe) ve `:disabled` ile. Tuşlar: Up/Down taşır, Left/Right bir sütun taşır, Home/End, Space seçimi değiştirir.

## Ayrıca bakınız

- [`Cluster`, kütüphane başvurusunda](../../../reference/navml/widgets/dialog/cluster/cluster.md#cluster)
- [CheckBoxes](check-boxes.md) ve [RadioButtons](radio-buttons.md), kütüphanenin iki kümesi
- [Control](control.md), temel sınıfı
