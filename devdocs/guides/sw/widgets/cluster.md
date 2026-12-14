<!-- source: 312ba75240ee -->
# Cluster

Kile ambacho safu ya [visanduku vya kuteua](check-boxes.md) na safu ya [vitufe vya redio](radio-buttons.md) vinashiriki, `TCluster` ya Turbo Vision: [Control](control.md) inayochora vipengee vyake yenyewe, kila kimoja maelezo yenye alama mbele, husogea kati yao kwa vitufe vya mishale na hujibu herufi ya kila kipengee. Iundie darasa dogo (subclass) kwa chaguo lenye kanuni yake yenyewe; kile alama ya kipengee huonyesha na kile Space hukifanyia ndiyo tofauti yote ya darasa dogo.

![Kisanduku cha mazungumzo ambapo vionjo viwili kati ya vitano vinaweza kuchaguliwa; viwili vikiwa vimechaguliwa, vilivyobaki vimefifishwa](../../en/widgets/shots/cluster.svg)

## Katika markup

Darasa dogo lililoandikwa katika Python huwekwa katika markup kama cluster za maktaba, `items` zikitafsiriwa kama zao zinavyotafsiriwa:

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

Ingiza darasa lako mwenyewe mahali pake (`from myapp.picks import Picks`) mara litakapokuwa katika moduli yake yenyewe.

## Katika Python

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

Darasa msingi hufanya yaliyobaki: vitufe vya mishale hupita juu ya kipengee kilichofifishwa, kubofya au herufi haviichukui, na alama hutoka kwenye mwonekano wa programu (`[X]`, `(•)`, au visanduku). Cluster fupi kuliko vipengee vyake huendelea katika safu ya pili.

Kiteuzi (selector) cha aina hulinganisha kwa jina la darasa katika daraja lote la urithi, kwa hiyo `Cluster::item:disabled` tayari hufifisha vipengee isivyoweza kuvichukua; rangi zake ni zake kutoa, hapa katika rangi za cluster za kisanduku cha mazungumzo:

```nss
Picks                   { fg: $dialog-cluster-normal-fg; bg: $dialog-cluster-normal-bg }
Picks::item:selected    { fg: $dialog-cluster-selected-fg; bg: $dialog-cluster-selected-bg }
Picks::shortcut         { fg: $dialog-cluster-shortcut-fg }
```

Iundie `CheckBoxes` darasa dogo badala yake na utarithi mwonekano wake pia.

## Kile darasa dogo hubatilisha

| Mbinu | Jibu la darasa msingi | Huamua nini |
|---|---|---|
| `chosen(index)` | `False` | Kama kipengee kimewashwa. |
| `toggle(index)` | hakuna kitu | Kile Space, kubofya au herufi ya kipengee hufanya. |
| `mark_index(index)` | `1` kikiwa kimechaguliwa, vinginevyo `0` | Ni ipi kati ya alama tano huonyesha: `[ ]`, `[X]`, `[?]`, `( )`, `(•)`. |
| `mark_states(index)` | `{"checked": chosen}` | Hali ambazo sehemu `::mark` hupewa mtindo kwazo. |
| `item_enabled(index)` | biti yake ya `enable_mask` | Kama kinaweza kuchaguliwa. |

## Sifa

| Sifa | Chaguomsingi | Ni nini |
|---|---|---|
| `items` | `[]` | Maelezo, kila moja na `~letter~` ya hiari. |
| `value` | `0` | Kilichochaguliwa; maana yake ni ya darasa dogo (biti kwa kila kipengee, faharasa). |
| `sel` | `0` | Kipengee ambacho kibodi iko juu yake. Kukisogeza si kuchagua. |
| `enable_mask` | `-1` | Biti kwa kila kipengee: biti iliyofutwa hukififisha. |
| `tooltips` | `[]` | Kimoja kwa kila kipengee, sambamba na `items`; `""` hurudi kwenye `tooltip` ya cluster. |
| `look` (mtindo) | `auto` | Alama: `auto` hufuata programu, au seti kwa jina. |

Sehemu: `::item`, `::mark` na `::shortcut`, zenye `:selected` (kipengee cha kibodi wakati kina lengo) na `:disabled`. Vitufe: Up/Down husogeza, Left/Right husogeza safu, Home/End, Space hubadilisha hali.

## Tazama pia

- [`Cluster` katika marejeo ya maktaba](../../../reference/navml/widgets/dialog/cluster/cluster.md#cluster)
- [CheckBoxes](check-boxes.md) na [RadioButtons](radio-buttons.md), mbili za maktaba
- [Control](control.md), darasa lake msingi
