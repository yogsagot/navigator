<!-- source: 312ba75240ee -->
# Cluster

Bir sütün [belgi gutularynyň](check-boxes.md) we bir sütün [radio düwmeleriň](radio-buttons.md) umumy zady,
Turbo Vision-yň `TCluster`-i: öz elementlerini özi çyzýan, olaryň arasynda oklar bilen hereket edýän we her
elementiň harpyna jogap berýän [Control](control.md); her element öňünde belgisi bolan ýazgydyr. Öz düzgüni bolan
saýlaw üçin ondan kiçi klas döredilýär; elementiň belgisiniň näme görkezýändigi we Space-iň oňa näme edýändigi kiçi
klasyň ähli tapawudydyr.

![Bäş goşundydan ikisini saýlap bolýan dialog penjiresi; ikisi saýlananda galanlary çal reňkde](../../en/widgets/shots/cluster.svg)

## Belgilemede

Python-da ýazylan kiçi klas belgilemede kitaphananyň klasterleri ýaly ýerleşdirilýär, `items` olaryňky ýaly terjime
edilýär:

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

Öz klasyňyz aýratyn modulda bolanda, ony onuň ýerine import ediň (`from myapp.picks import Picks`).

## Python-da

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

Galanyny esasy klas edýär: oklar çal elementiň üstünden geçýär, basyş ýa-da harp ony almaýar, belgiler bolsa
programmanyň görnüşinden gelýär (`[X]`, `(•)` ýa-da gutular). Elementlerinden gysga klaster ikinji sütüne dowam
edýär.

Görnüş selektory klasyň adyna bütin iýerarhiýa boýunça gabat gelýär, şonuň üçin `Cluster::item:disabled` onuň
alyp bilmeýän elementlerini eýýäm çal edýär; onuň reňklerini bermek özüne degişli, bu ýerde dialog penjiresiniň
klaster reňklerinde:

```nss
Picks                   { fg: $dialog-cluster-normal-fg; bg: $dialog-cluster-normal-bg }
Picks::item:selected    { fg: $dialog-cluster-selected-fg; bg: $dialog-cluster-selected-bg }
Picks::shortcut         { fg: $dialog-cluster-shortcut-fg }
```

Onuň ýerine `CheckBoxes`-den kiçi klas döretseňiz, onuň görnüşini hem miras alarsyňyz.

## Kiçi klas nämäni täzeden kesgitleýär

| Metod | Esasy klasyň jogaby | Nämäni çözýär |
|---|---|---|
| `chosen(index)` | `False` | Elementiň saýlanandygyny. |
| `toggle(index)` | hiç zat | Space-iň, basyşyň ýa-da elementiň harpynyň näme edýändigini. |
| `mark_index(index)` | saýlanan bolsa `1`, ýogsa `0` | Bäş belginiň haýsysyny görkezýändigini: `[ ]`, `[X]`, `[?]`, `( )`, `(•)`. |
| `mark_states(index)` | `{"checked": chosen}` | `::mark` böleginiň stil berilýän ýagdaýlaryny. |
| `item_enabled(index)` | onuň `enable_mask` biti | Ony saýlap bolýandygyny. |

## Häsiýetler

| Häsiýet | Adaty baha | Näme |
|---|---|---|
| `items` | `[]` | Ýazgylar, her biri hökman däl `~letter~` bilen. |
| `value` | `0` | Saýlanan zat; onuň manysy kiçi klasa degişli (elemente bir bit, indeks). |
| `sel` | `0` | Klawiaturanyň haýsy elementde durandygy. Ony süýşürmek saýlamak däldir. |
| `enable_mask` | `-1` | Elemente bir bit: arassalanan bit ony çal edýär. |
| `tooltips` | `[]` | Elemente bir, `items` bilen deňme-deň; `""` klasteriň `tooltip`-ine gaýdýar. |
| `look` (stil) | `auto` | Belgiler: `auto` programma eýerýär ýa-da at boýunça toplum. |

Bölekler: `::item`, `::mark` we `::shortcut`, `:selected` (fokusda wagty klawiaturanyň elementi) we `:disabled` bilen.
Düwmeler: Up/Down hereket edýär, Left/Right bir sütün hereket edýär, Home/End, Space üýtgedýär.

## Şeýle hem serediň

- [`Cluster` kitaphana salgylanmasynda](../../../reference/navml/widgets/dialog/cluster/cluster.md#cluster)
- [CheckBoxes](check-boxes.md) we [RadioButtons](radio-buttons.md), kitaphananyň ikisi
- [Control](control.md), onuň esasy klasy
