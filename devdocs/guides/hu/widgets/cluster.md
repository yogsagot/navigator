<!-- source: 312ba75240ee -->
# Cluster

Ami egy oszlopnyi [jelölőnégyzetben](check-boxes.md) és egy oszlopnyi [választógombban](radio-buttons.md) közös, a
Turbo Vision `TCluster`-je: olyan [Control](control.md), amely maga rajzolja ki az elemeit (mindegyik egy felirat egy
jellel előtte), a nyilakkal mozog köztük, és minden elem betűjére válaszol. Származtasson belőle alosztályt egy saját
szabályú választáshoz; hogy egy elem jele mit mutat és mit tesz vele a Space, az alosztályok egész különbsége.

![Egy párbeszédablak, amelyben öt feltétből kettő választható; kettő kiválasztása után a többi szürke](../../en/widgets/shots/cluster.svg)

## A jelölőnyelvben

A Pythonban írt alosztály úgy kerül a jelölésbe, mint a könyvtár clusterei, az `items` ugyanúgy fordítva, mint
azokéi:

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

Amint saját modulba került, importálja a helyére a saját osztályát (`from myapp.picks import Picks`).

## Pythonban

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

A többit az alaposztály végzi: a nyilak átlépik a szürke elemet, egy kattintás vagy egy betű nem választja ki, a jelek
pedig az alkalmazás megjelenéséből jönnek (`[X]`, `(•)` vagy dobozok). Az elemeinél alacsonyabb cluster második
oszlopban folytatódik.

A típusszelektor az osztálynévre illeszkedik a teljes hierarchián át, így a `Cluster::item:disabled` már elszürkíti
azokat az elemeket, amelyeket nem vehet fel; a színeit viszont önmagának kell megadnia, itt a párbeszédablak
cluster-színeivel:

```nss
Picks                   { fg: $dialog-cluster-normal-fg; bg: $dialog-cluster-normal-bg }
Picks::item:selected    { fg: $dialog-cluster-selected-fg; bg: $dialog-cluster-selected-bg }
Picks::shortcut         { fg: $dialog-cluster-shortcut-fg }
```

Ha a `CheckBoxes`-ból származtat, a megjelenését is örökli.

## Amit egy alosztály felülír

| Metódus | Az alaposztály válasza | Mit dönt el |
|---|---|---|
| `chosen(index)` | `False` | Be van-e kapcsolva az elem. |
| `toggle(index)` | semmi | Mit tesz a Space, egy kattintás vagy az elem betűje. |
| `mark_index(index)` | `1`, ha kiválasztott, különben `0` | Az öt jel közül melyiket mutatja: `[ ]`, `[X]`, `[?]`, `( )`, `(•)`. |
| `mark_states(index)` | `{"checked": chosen}` | Az állapotok, amelyek szerint a `::mark` rész stílust kap. |
| `item_enabled(index)` | az `enable_mask` bitje | Kiválasztható-e. |

## Tulajdonságok

| Tulajdonság | Alapérték | Mi ez |
|---|---|---|
| `items` | `[]` | A feliratok, mindegyik egy opcionális `~betű~`-vel. |
| `value` | `0` | Ami ki van választva; a jelentése az alosztályé (elemenként egy bit, egy index). |
| `sel` | `0` | Melyik elemen áll a billentyűzet. Az áthelyezése nem választás. |
| `enable_mask` | `-1` | Elemenként egy bit: a törölt bit elszürkíti az elemet. |
| `tooltips` | `[]` | Elemenként egy, az `items`-szel párhuzamosan; a `""` a cluster `tooltip`-jére esik vissza. |
| `look` (stílus) | `auto` | A jelek: az `auto` az alkalmazást követi, vagy egy készlet név szerint. |

Részek: `::item`, `::mark` és `::shortcut`, a `:selected` (a billentyűzet eleme fókuszban) és a `:disabled`
állapottal. Billentyűk: Up/Down mozog, Left/Right egy oszlopnyit mozog, Home/End, a Space átvált.

## Lásd még

- [`Cluster` a könyvtári referenciában](../../../reference/navml/widgets/dialog/cluster/cluster.md#cluster)
- [CheckBoxes](check-boxes.md) és [RadioButtons](radio-buttons.md), a könyvtár két clustere
- [Control](control.md), az alaposztálya
