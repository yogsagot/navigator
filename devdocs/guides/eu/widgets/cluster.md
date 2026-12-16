<!-- source: 312ba75240ee -->
# Cluster

[Kontrol-laukien](check-boxes.md) zutabe batek eta [aukera-botoien](radio-buttons.md) zutabe batek komunean dutena, Turbo Vision-en `TCluster`: bere elementuak berak margotzen dituen [Control](control.md) bat, elementu bakoitza aurrean marka bat duen etiketa bat; geziekin mugitzen da haien artean eta elementu guztien letrei erantzuten die. Egin azpiklase bat bere arau propioa duen aukera baterako; elementu baten markak zer erakusten duen eta Space-k hari zer egiten dion, horixe da azpiklasearen alde guztia.

![Elkarrizketa-koadro bat, pizzaren bost osagaietatik bi aukeratu daitezkeena; bi aukeratuta, gainerakoak grisez daude](../../en/widgets/shots/cluster.svg)

## Markaketan

Python-en idatzitako azpiklase bat markaketan liburutegiaren cluster-ak bezala jartzen da, eta haren `items` haienak bezala itzultzen dira:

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

Inportatu zure klase propioa haren lekuan (`from myapp.picks import Picks`) bere modulu propioan dagoenean.

## Pythonen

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

Gainerakoa oinarrizko klaseak egiten du: geziek grisez dagoen elementuaren gainetik pasatzen dira, klik batek edo letra batek ez du halakorik aukeratzen, eta markak aplikazioaren itxuratik datoz (`[X]`, `(•)`, edo laukiak). Bere elementuak baino laburragoa den cluster bat bigarren zutabe batean jarraitzen du.

Mota-hautatzaile batek klase-izenaren arabera bat egiten du hierarkia osoan, beraz `Cluster::item:disabled` hautatzaileak dagoeneko grisez jartzen ditu aukeratu ezin dituen elementuak; bere koloreak berak eman behar ditu, hemen elkarrizketa-koadroaren cluster-koloreetan:

```nss
Picks                   { fg: $dialog-cluster-normal-fg; bg: $dialog-cluster-normal-bg }
Picks::item:selected    { fg: $dialog-cluster-selected-fg; bg: $dialog-cluster-selected-bg }
Picks::shortcut         { fg: $dialog-cluster-shortcut-fg }
```

Egin `CheckBoxes` klasearen azpiklase bat horren ordez, eta haren itxura ere heredatuko duzu.

## Azpiklase batek gainidazten duena

| Metodoa | Oinarrizko klasearen erantzuna | Zer erabakitzen duen |
|---|---|---|
| `chosen(index)` | `False` | Elementua aktibatuta dagoen ala ez. |
| `toggle(index)` | ezer ez | Space-k, klik batek edo elementuaren letrak zer egiten duen. |
| `mark_index(index)` | `1` aukeratuta badago, bestela `0` | Bost marketatik zein erakusten duen: `[ ]`, `[X]`, `[?]`, `( )`, `(•)`. |
| `mark_states(index)` | `{"checked": chosen}` | `::mark` zatiaren estiloa zehazten duten egoerak. |
| `item_enabled(index)` | bere `enable_mask` bita | Aukeratu daitekeen ala ez. |

## Propietateak

| Propietatea | Lehenetsia | Zer den |
|---|---|---|
| `items` | `[]` | Etiketak, bakoitza aukerako `~letter~` batekin. |
| `value` | `0` | Aukeratuta dagoena; haren esanahia azpiklasearena da (bit bat elementu bakoitzeko, indize bat). |
| `sel` | `0` | Teklatua zein elementutan dagoen. Hura mugitzea ez da aukeratzea. |
| `enable_mask` | `-1` | Bit bat elementu bakoitzeko: garbitutako bit batek grisez jartzen du. |
| `tooltips` | `[]` | Bat elementu bakoitzeko, `items` zerrendarekin bat; `""` denean, cluster-aren `tooltip` erabiltzen da. |
| `look` (estiloa) | `auto` | Markak: `auto` aplikazioari jarraitzen dio, edo multzo bat izenez. |

Zatiak: `::item`, `::mark` eta `::shortcut`, `:selected` (teklatuaren elementua, fokua duenean) eta `:disabled` egoerekin. Teklak: Up/Down mugitzen dira, Left/Right zutabe bat mugitzen dira, Home/End, Space-k txandakatzen du.

## Ikusi hauek ere

- [`Cluster` liburutegiaren erreferentzian](../../../reference/navml/widgets/dialog/cluster/cluster.md#cluster)
- [CheckBoxes](check-boxes.md) eta [RadioButtons](radio-buttons.md), liburutegiaren biak
- [Control](control.md), haren oinarria
