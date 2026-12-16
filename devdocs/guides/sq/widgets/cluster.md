<!-- source: 312ba75240ee -->
# Cluster

Ajo që kanë të përbashkët një kolonë [kutish zgjedhjeje](check-boxes.md) dhe një kolonë [butonash radio](radio-buttons.md), `TCluster` i Turbo Vision: një [Control](control.md) që vizaton vetë elementet e veta, secili një titull me një shenjë përpara, lëviz mes tyre me shigjetat dhe i përgjigjet shkronjës së çdo elementi. Krijoni një nënklasë të tij për një zgjedhje me rregull të vetin; çfarë tregon shenja e një elementi dhe çfarë i bën Space atij janë i gjithë dallimi i nënklasës.

![Një kuti dialogu ku mund të zgjidhen dy përbërës nga pesë; me dy të zgjedhur, të tjerët janë gri](../../en/widgets/shots/cluster.svg)

## Në shënjim

Një nënklasë e shkruar në Python vendoset në shënjim si grupet (cluster) e bibliotekës, me `items` të përkthyer ashtu si të tyret:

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

Importoni klasën tuaj në vend të saj (`from myapp.picks import Picks`) sapo të jetë në një modul më vete.

## Në Python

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

Pjesën tjetër e bën klasa bazë: shigjetat kalojnë mbi një element gri, një klikim ose një shkronjë nuk e zgjedh atë, dhe shenjat vijnë nga pamja e aplikacionit (`[X]`, `(•)`, ose kuti). Një grup më i shkurtër se elementet e tij vazhdon në një kolonë të dytë.

Një përzgjedhës tipi përputhet sipas emrit të klasës në të gjithë hierarkinë, kështu që `Cluster::item:disabled` i bën tashmë gri elementet që nuk mund t'i marrë; ngjyrat e tij i jep ai vetë, këtu me ngjyrat e grupeve të kutisë së dialogut:

```nss
Picks                   { fg: $dialog-cluster-normal-fg; bg: $dialog-cluster-normal-bg }
Picks::item:selected    { fg: $dialog-cluster-selected-fg; bg: $dialog-cluster-selected-bg }
Picks::shortcut         { fg: $dialog-cluster-shortcut-fg }
```

Nëse krijoni një nënklasë të `CheckBoxes`, trashëgoni edhe pamjen e saj.

## Çfarë mbishkruan një nënklasë

| Metoda | Përgjigjja e klasës bazë | Çfarë vendos |
|---|---|---|
| `chosen(index)` | `False` | Nëse elementi është i aktivizuar. |
| `toggle(index)` | asgjë | Çfarë bën Space, një klikim ose shkronja e elementit. |
| `mark_index(index)` | `1` nëse është zgjedhur, përndryshe `0` | Cilën nga pesë shenjat tregon: `[ ]`, `[X]`, `[?]`, `( )`, `(•)`. |
| `mark_states(index)` | `{"checked": chosen}` | Gjendjet sipas të cilave stilizohet pjesa `::mark`. |
| `item_enabled(index)` | biti i tij në `enable_mask` | Nëse mund të zgjidhet. |

## Vetitë

| Vetia | Parazgjedhja | Çfarë është |
|---|---|---|
| `items` | `[]` | Titujt, secili me një `~letter~` opsionale. |
| `value` | `0` | Çfarë është zgjedhur; kuptimin ia jep nënklasa (një bit për element, një indeks). |
| `sel` | `0` | Elementi ku ndodhet tastiera. Lëvizja e tij nuk është zgjedhje. |
| `enable_mask` | `-1` | Një bit për element: një bit i pastruar e bën gri. |
| `tooltips` | `[]` | Një për element, në hap me `items`; `""` kthehet te `tooltip` i grupit. |
| `look` (stil) | `auto` | Shenjat: `auto` ndjek aplikacionin, ose një grup me emër. |

Pjesët: `::item`, `::mark` dhe `::shortcut`, me `:selected` (elementi i tastierës kur ka fokusin) dhe `:disabled`. Tastet: Up/Down lëvizin, Left/Right lëvizin një kolonë, Home/End, Space e ndryshon gjendjen.

## Shihni edhe

- [`Cluster` në referencën e bibliotekës](../../../reference/navml/widgets/dialog/cluster/cluster.md#cluster)
- [CheckBoxes](check-boxes.md) dhe [RadioButtons](radio-buttons.md), dy të bibliotekës
- [Control](control.md), klasa e tij bazë
