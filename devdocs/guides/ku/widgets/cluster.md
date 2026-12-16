<!-- source: 312ba75240ee -->
# Cluster

Ya ku stûneke [qutiyên nîşankirinê](check-boxes.md) û stûneke [bişkojkên radyoyê](radio-buttons.md) bi hev re hene,
`TCluster`-a Turbo Vision-ê: [Control](control.md)-ek ku hêmanên xwe bi xwe xêz dike, her yek sernavek bi nîşanekê li
pêş, bi tîran di navbera wan de diçe û bersiva tîpa her hêmanê dide. Ji bo hilbijartineke bi qaîdeyeke xwe subclass-a
wê çêke; ya ku nîşana hêmanekê nîşan dide û ya ku Space pê dike, hemû cudahiya subclass-ê ye.

![Diyalogek ku tê de du malzemeyên ser ji pêncan dikarin bên hilbijartin; bi duyan hilbijartî, yên din gewr in](../../en/widgets/shots/cluster.svg)

## Di nîşankirinê de

Subclass-eke bi Python nivîsandî wek cluster-ên pirtûkxaneyê di nîşankirinê de tê danîn, `items` wek yên wan tên
wergerandin:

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

Class-a xwe li şûna wê import bike (`from myapp.picks import Picks`) gava ew di moduleke xwe de be.

## Di Python-ê de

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

Class-a bingehîn yên mayî dike: tîr di ser hêmaneke gewr re derbas dibin, tikandinek an tîpek wê nagire, û nîşan ji
xuyabûna sepanê tên (`[X]`, `(•)`, an qutî). Cluster-a ku ji hêmanên xwe kurttir e, berdewam dike nav stûneke duyem.

Hilbijêrekî (selector) cureyê li gorî navê class-ê li ser tevahiya hiyerarşiyê li hev tê, ji ber vê yekê
`Cluster::item:disabled` jixwe hêmanên ku ew nikare bigire gewr dike; rengên wê yên wê ne ku bide, li vir bi rengên
cluster-a diyalogê:

```nss
Picks                   { fg: $dialog-cluster-normal-fg; bg: $dialog-cluster-normal-bg }
Picks::item:selected    { fg: $dialog-cluster-selected-fg; bg: $dialog-cluster-selected-bg }
Picks::shortcut         { fg: $dialog-cluster-shortcut-fg }
```

Li şûna wê subclass-a `CheckBoxes` çêke û tu xuyabûna wê jî mîras digirî.

## Subclass çi ji nû ve dinivîse

| Metod | Bersiva class-a bingehîn | Çi biryar dide |
|---|---|---|
| `chosen(index)` | `False` | Gelo hêman vekirî ye. |
| `toggle(index)` | tiştek nake | Space, tikandinek an tîpa hêmanê çi dike. |
| `mark_index(index)` | `1` heke hilbijartî be, wekî din `0` | Ji pênc nîşanan kîjanê nîşan dide: `[ ]`, `[X]`, `[?]`, `( )`, `(•)`. |
| `mark_states(index)` | `{"checked": chosen}` | Rewşên ku beşa `::mark` li gorî wan tê şêwazkirin. |
| `item_enabled(index)` | bita wê ya `enable_mask` | Gelo dikare bê hilbijartin. |

## Taybetmendî

| Taybetmendî | Pêşdanasîn | Çi ye |
|---|---|---|
| `items` | `[]` | Sernav, her yek bi `~tîpekê~` ya bijarte. |
| `value` | `0` | Ya ku hilbijartî ye; wateya wê ya subclass-ê ye (bitek ji bo her hêmanê, îndeksek). |
| `sel` | `0` | Klavye li ser kîjan hêmanê ye. Livandina wê ne hilbijartin e. |
| `enable_mask` | `-1` | Bitek ji bo her hêmanê: bita paqijkirî wê gewr dike. |
| `tooltips` | `[]` | Yek ji bo her hêmanê, bi `items` re hevgav; `""` vedigere ser `tooltip`-a cluster-ê. |
| `look` (şêwaz) | `auto` | Nîşan: `auto` li pey sepanê diçe, an komek bi navê wê. |

Beş: `::item`, `::mark` û `::shortcut`, bi `:selected` (hêmana klavyeyê dema di fokusê de ye) û `:disabled`.
Bişkojk: Up/Down diçin, Left/Right stûnekê diçin, Home/End, Space diguherîne.

## Binêre jî

- [`Cluster` di referansa pirtûkxaneyê de](../../../reference/navml/widgets/dialog/cluster/cluster.md#cluster)
- [CheckBoxes](check-boxes.md) û [RadioButtons](radio-buttons.md), herdu yên pirtûkxaneyê
- [Control](control.md), class-a wê ya bingehîn
