<!-- source: 312ba75240ee -->
# Cluster

Det, en kolonne af [afkrydsningsfelter](check-boxes.md) og en kolonne af [radioknapper](radio-buttons.md) har til
fælles, Turbo Visions `TCluster`: en [Control](control.md), der selv tegner sine punkter, hvert en tekst med et mærke
foran, flytter mellem dem med piletasterne og svarer på hvert punkts bogstav. Lav en underklasse af den til et valg
med sin egen regel; hvad et punkts mærke viser, og hvad Space gør ved det, er hele forskellen i underklassen.

![En dialogboks, hvor to af fem pizzafyld kan vælges; når to er valgt, er resten nedtonede](../../en/widgets/shots/cluster.svg)

## I markup

En underklasse skrevet i Python placeres i markup som bibliotekets clusters, og `items` oversættes, som deres
bliver:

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

Importér din egen klasse i stedet (`from myapp.picks import Picks`), når den ligger i sit eget modul.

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

Basisklassen klarer resten: piletasterne springer over et nedtonet punkt, et klik eller et bogstav tager det ikke,
og mærkerne kommer fra programmets udseende (`[X]`, `(•)` eller bokse). En cluster, der er kortere end sine
punkter, fortsætter i en anden kolonne.

En typeselektor matcher på klassenavn i hele hierarkiet, så `Cluster::item:disabled` nedtoner allerede de punkter,
den ikke kan tage; dens farver er dens egne at give, her i dialogboksens cluster-farver:

```nss
Picks                   { fg: $dialog-cluster-normal-fg; bg: $dialog-cluster-normal-bg }
Picks::item:selected    { fg: $dialog-cluster-selected-fg; bg: $dialog-cluster-selected-bg }
Picks::shortcut         { fg: $dialog-cluster-shortcut-fg }
```

Lav i stedet en underklasse af `CheckBoxes`, så arver du også dens udseende.

## Hvad en underklasse tilsidesætter

| Metode | Basisklassens svar | Hvad den afgør |
|---|---|---|
| `chosen(index)` | `False` | Om punktet er slået til. |
| `toggle(index)` | ingenting | Hvad Space, et klik eller punktets bogstav gør. |
| `mark_index(index)` | `1` hvis valgt, ellers `0` | Hvilket af de fem mærker den viser: `[ ]`, `[X]`, `[?]`, `( )`, `(•)`. |
| `mark_states(index)` | `{"checked": chosen}` | De tilstande, delen `::mark` styles efter. |
| `item_enabled(index)` | dens bit i `enable_mask` | Om det kan vælges. |

## Egenskaber

| Egenskab | Standard | Hvad den er |
|---|---|---|
| `items` | `[]` | Teksterne, hver med et valgfrit `~bogstav~`. |
| `value` | `0` | Hvad der er valgt; betydningen er underklassens (en bit pr. punkt, et indeks). |
| `sel` | `0` | Hvilket punkt tastaturet står på. At flytte det er ikke at vælge. |
| `enable_mask` | `-1` | En bit pr. punkt: en nulstillet bit nedtoner det. |
| `tooltips` | `[]` | Ét pr. punkt, i takt med `items`; `""` falder tilbage på clusterens `tooltip`. |
| `look` (stil) | `auto` | Mærkerne: `auto` følger programmet, ellers et sæt ved navn. |

Dele: `::item`, `::mark` og `::shortcut`, med `:selected` (tastaturets punkt, mens den har fokus) og `:disabled`.
Taster: Up/Down flytter, Left/Right flytter en kolonne, Home/End, Space slår til og fra.

## Se også

- [`Cluster` i biblioteksreferencen](../../../reference/navml/widgets/dialog/cluster/cluster.md#cluster)
- [CheckBoxes](check-boxes.md) og [RadioButtons](radio-buttons.md), bibliotekets to
- [Control](control.md), dens basisklasse
