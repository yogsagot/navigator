<!-- source: 312ba75240ee -->
# Cluster

Det en kolonne med [avmerkingsbokser](check-boxes.md) og en kolonne med [alternativknapper](radio-buttons.md) har felles, Turbo Visions `TCluster`: en [Control](control.md) som tegner sine egne elementer, hvert en tekst med et merke foran, flytter mellom dem med piltastene og svarer på hvert elements bokstav. Lag en underklasse for et valg med en egen regel; hva et elements merke viser og hva Space gjør med det, er hele forskjellen mellom underklassene.

![En dialogboks der to av fem fyll kan velges; med to valgt er resten grået ut](../../en/widgets/shots/cluster.svg)

## I markering

En underklasse skrevet i Python plasseres i markering som bibliotekets clustere, med `items` oversatt slik deres blir:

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

Importer din egen klasse i stedet (`from myapp.picks import Picks`) når den ligger i en egen modul.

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

Baseklassen gjør resten: piltastene hopper over et grået element, et klikk eller en bokstav tar det ikke, og merkene kommer fra programmets utseende (`[X]`, `(•)` eller bokser). Et cluster som er lavere enn elementene sine, fortsetter i en andre kolonne.

En typeselektor treffer på klassenavn gjennom hele hierarkiet, så `Cluster::item:disabled` gråer allerede ut elementene den ikke kan ta; fargene er dens egne å gi, her i dialogboksens cluster-farger:

```nss
Picks                   { fg: $dialog-cluster-normal-fg; bg: $dialog-cluster-normal-bg }
Picks::item:selected    { fg: $dialog-cluster-selected-fg; bg: $dialog-cluster-selected-bg }
Picks::shortcut         { fg: $dialog-cluster-shortcut-fg }
```

Lag en underklasse av `CheckBoxes` i stedet, så arver du også utseendet dens.

## Hva en underklasse overstyrer

| Metode | Baseklassens svar | Hva den avgjør |
|---|---|---|
| `chosen(index)` | `False` | Om elementet er på. |
| `toggle(index)` | ingenting | Hva Space, et klikk eller elementets bokstav gjør. |
| `mark_index(index)` | `1` hvis valgt, ellers `0` | Hvilket av de fem merkene det viser: `[ ]`, `[X]`, `[?]`, `( )`, `(•)`. |
| `mark_states(index)` | `{"checked": chosen}` | Tilstandene `::mark`-delen styles etter. |
| `item_enabled(index)` | dens `enable_mask`-bit | Om det kan velges. |

## Egenskaper

| Egenskap | Standard | Hva den er |
|---|---|---|
| `items` | `[]` | Tekstene, hver med en valgfri `~bokstav~`. |
| `value` | `0` | Det som er valgt; betydningen bestemmer underklassen (en bit per element, en indeks). |
| `sel` | `0` | Hvilket element tastaturet står på. Å flytte det er ikke å velge. |
| `enable_mask` | `-1` | En bit per element: en nullstilt bit gråer det ut. |
| `tooltips` | `[]` | Ett per element, i takt med `items`; `""` faller tilbake på clusterets `tooltip`. |
| `look` (stil) | `auto` | Merkene: `auto` følger programmet, eller et sett ved navn. |

Deler: `::item`, `::mark` og `::shortcut`, med `:selected` (tastaturets element mens det har fokus) og `:disabled`. Taster: Up/Down flytter, Left/Right flytter en kolonne, Home/End, Space slår av og på.

## Se også

- [`Cluster` i bibliotekreferansen](../../../reference/navml/widgets/dialog/cluster/cluster.md#cluster)
- [CheckBoxes](check-boxes.md) og [RadioButtons](radio-buttons.md), bibliotekets to
- [Control](control.md), baseklassen dens
