<!-- source: 312ba75240ee -->
# Cluster

Det som en kolumn [kryssrutor](check-boxes.md) och en kolumn [alternativknappar](radio-buttons.md) har gemensamt,
Turbo Visions `TCluster`: en [Control](control.md) som ritar sina egna poster, var och en en rubrik med en markering
framför, flyttar mellan dem med pilarna och svarar på varje posts bokstav. Gör en underklass av den för ett val med en
egen regel; vad en posts markering visar och vad Space gör med den är hela skillnaden mellan underklasserna.

![En dialogruta där två av fem pålägg kan väljas; när två är valda är resten gråade](../../en/widgets/shots/cluster.svg)

## I märkspråket

En underklass skriven i Python placeras i märkspråket som bibliotekets egna, och `items` översätts som deras:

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

Importera din egen klass i dess ställe (`from myapp.picks import Picks`) när den ligger i en egen modul.

## I Python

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

Basklassen gör resten: pilarna hoppar över en gråad post, ett klick eller en bokstav väljer den inte, och markeringarna
kommer från programmets utseende (`[X]`, `(•)` eller rutor). En cluster som är kortare än sina poster fortsätter i en
andra kolumn.

En typselektor matchar på klassnamn över hela hierarkin, så `Cluster::item:disabled` gråar redan de poster den inte
kan välja; färgerna är dess egna att ge, här i dialogrutans färger för clusters:

```nss
Picks                   { fg: $dialog-cluster-normal-fg; bg: $dialog-cluster-normal-bg }
Picks::item:selected    { fg: $dialog-cluster-selected-fg; bg: $dialog-cluster-selected-bg }
Picks::shortcut         { fg: $dialog-cluster-shortcut-fg }
```

Gör i stället en underklass av `CheckBoxes` så ärver du dess utseende också.

## Vad en underklass åsidosätter

| Metod | Basklassens svar | Vad den avgör |
|---|---|---|
| `chosen(index)` | `False` | Om posten är på. |
| `toggle(index)` | ingenting | Vad Space, ett klick eller postens bokstav gör. |
| `mark_index(index)` | `1` om vald, annars `0` | Vilken av de fem markeringarna den visar: `[ ]`, `[X]`, `[?]`, `( )`, `(•)`. |
| `mark_states(index)` | `{"checked": chosen}` | Tillstånden som delen `::mark` stylas efter. |
| `item_enabled(index)` | dess bit i `enable_mask` | Om den kan väljas. |

## Egenskaper

| Egenskap | Standard | Vad det är |
|---|---|---|
| `items` | `[]` | Rubrikerna, var och en med en valfri `~bokstav~`. |
| `value` | `0` | Det som är valt; vad det betyder bestämmer underklassen (en bit per post, ett index). |
| `sel` | `0` | Vilken post tangentbordet står på. Att flytta den är inte att välja. |
| `enable_mask` | `-1` | En bit per post: en nollställd bit gråar den. |
| `tooltips` | `[]` | Ett per post, i takt med `items`; `""` faller tillbaka på clusterns `tooltip`. |
| `look` (stil) | `auto` | Markeringarna: `auto` följer programmet, eller en uppsättning med namn. |

Delar: `::item`, `::mark` och `::shortcut`, med `:selected` (tangentbordets post när den har fokus) och `:disabled`.
Tangenter: Up/Down flyttar, Left/Right flyttar en kolumn, Home/End, Space växlar.

## Se även

- [`Cluster` i biblioteksreferensen](../../../reference/navml/widgets/dialog/cluster/cluster.md#cluster)
- [CheckBoxes](check-boxes.md) och [RadioButtons](radio-buttons.md), bibliotekets två
- [Control](control.md), dess basklass
