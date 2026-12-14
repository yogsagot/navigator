<!-- source: 312ba75240ee -->
# Cluster

Ce au în comun o coloană de [casete de bifare](check-boxes.md) și o coloană de [butoane radio](radio-buttons.md), `TCluster` din Turbo Vision: un [Control](control.md) care își desenează singur elementele, fiecare un titlu cu un marcaj în față, se mută între ele cu săgețile și răspunde la litera fiecărui element. Derivați din el o subclasă pentru o alegere cu o regulă proprie; ce arată marcajul unui element și ce îi face Space sunt toată diferența subclasei.

![O casetă de dialog în care se pot alege două ingrediente din cinci; cu două alese, restul sunt estompate](../../en/widgets/shots/cluster.svg)

## În marcaj

O subclasă scrisă în Python se pune în marcaj ca grupurile bibliotecii, iar `items` se traduce așa cum se traduc ale lor:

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

Importați propria clasă în locul ei (`from myapp.picks import Picks`) după ce se află într-un modul propriu.

## În Python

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

Clasa de bază face restul: săgețile trec peste un element estompat, un clic sau o literă nu îl alege, iar marcajele vin din aspectul aplicației (`[X]`, `(•)` sau casete). Un grup mai scurt decât elementele sale continuă într-o a doua coloană.

Un selector de tip se potrivește după numele clasei pe toată ierarhia, așa că `Cluster::item:disabled` estompează deja elementele pe care nu le poate alege; culorile îi aparțin, aici culorile grupurilor din caseta de dialog:

```nss
Picks                   { fg: $dialog-cluster-normal-fg; bg: $dialog-cluster-normal-bg }
Picks::item:selected    { fg: $dialog-cluster-selected-fg; bg: $dialog-cluster-selected-bg }
Picks::shortcut         { fg: $dialog-cluster-shortcut-fg }
```

Derivați în schimb din `CheckBoxes` și moșteniți și aspectul ei.

## Ce suprascrie o subclasă

| Metodă | Răspunsul clasei de bază | Ce decide |
|---|---|---|
| `chosen(index)` | `False` | Dacă elementul este activ. |
| `toggle(index)` | nimic | Ce face Space, un clic sau litera elementului. |
| `mark_index(index)` | `1` dacă este ales, altfel `0` | Care dintre cele cinci marcaje îl arată: `[ ]`, `[X]`, `[?]`, `( )`, `(•)`. |
| `mark_states(index)` | `{"checked": chosen}` | Stările după care se stilizează partea `::mark`. |
| `item_enabled(index)` | bitul său din `enable_mask` | Dacă poate fi ales. |

## Proprietăți

| Proprietate | Implicit | Ce este |
|---|---|---|
| `items` | `[]` | Titlurile, fiecare cu un `~letter~` opțional. |
| `value` | `0` | Ce este ales; semnificația îi aparține subclasei (un bit pe element, un index). |
| `sel` | `0` | Elementul pe care se află tastatura. A-l muta nu înseamnă a alege. |
| `enable_mask` | `-1` | Un bit pe element: un bit șters îl estompează. |
| `tooltips` | `[]` | Unul pe element, în pas cu `items`; `""` revine la `tooltip`-ul grupului. |
| `look` (stil) | `auto` | Marcajele: `auto` urmează aplicația, sau un set după nume. |

Părți: `::item`, `::mark` și `::shortcut`, cu `:selected` (elementul tastaturii cât timp are focusul) și `:disabled`. Taste: Up/Down mută, Left/Right mută cu o coloană, Home/End, Space comută.

## Vedeți și

- [`Cluster` în referința bibliotecii](../../../reference/navml/widgets/dialog/cluster/cluster.md#cluster)
- [CheckBoxes](check-boxes.md) și [RadioButtons](radio-buttons.md), cele două ale bibliotecii
- [Control](control.md), clasa sa de bază
