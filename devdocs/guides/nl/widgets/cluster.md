<!-- source: 312ba75240ee -->
# Cluster

Wat een kolom [selectievakjes](check-boxes.md) en een kolom [keuzerondjes](radio-buttons.md) gemeen hebben, Turbo
Vision's `TCluster`: een [Control](control.md) dat zijn eigen items tekent, elk een opschrift met een markering
ervoor, er met de pijltoetsen tussen beweegt en op de letter van elk item antwoordt. Maak er een subklasse van voor
een keuze met een eigen regel; wat de markering van een item toont en wat Space ermee doet, is het hele verschil van
de subklasse.

![Een dialoogvenster waarin twee van de vijf toppings gekozen kunnen worden; met twee gekozen zijn de rest grijs](../../en/widgets/shots/cluster.svg)

## In opmaak

Een in Python geschreven subklasse wordt in opmaak geplaatst zoals de clusters van de bibliotheek, met `items`
vertaald zoals de hunne:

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

Importeer uw eigen klasse op die plaats (`from myapp.picks import Picks`) zodra ze in een eigen module staat.

## In Python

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

De basisklasse doet de rest: de pijltoetsen slaan een grijs item over, een klik of een letter neemt er geen, en de
markeringen komen uit het uiterlijk van de applicatie (`[X]`, `(•)`, of vakjes). Een cluster dat korter is dan zijn
items loopt door in een tweede kolom.

Een typeselector matcht op klassenaam over de hele hiërarchie, dus `Cluster::item:disabled` maakt de items die het
niet kan nemen al grijs; zijn kleuren zijn de zijne om te geven, hier in de clusterkleuren van het dialoogvenster:

```nss
Picks                   { fg: $dialog-cluster-normal-fg; bg: $dialog-cluster-normal-bg }
Picks::item:selected    { fg: $dialog-cluster-selected-fg; bg: $dialog-cluster-selected-bg }
Picks::shortcut         { fg: $dialog-cluster-shortcut-fg }
```

Maak in plaats daarvan een subklasse van `CheckBoxes`, dan erft u ook het uiterlijk ervan.

## Wat een subklasse overschrijft

| Methode | Antwoord van de basisklasse | Wat het bepaalt |
|---|---|---|
| `chosen(index)` | `False` | Of het item aan staat. |
| `toggle(index)` | niets | Wat Space, een klik of de letter van het item doet. |
| `mark_index(index)` | `1` indien gekozen, anders `0` | Welke van de vijf markeringen het toont: `[ ]`, `[X]`, `[?]`, `( )`, `(•)`. |
| `mark_states(index)` | `{"checked": chosen}` | De toestanden waarnaar het deel `::mark` gestijld wordt. |
| `item_enabled(index)` | zijn bit in `enable_mask` | Of het gekozen kan worden. |

## Eigenschappen

| Eigenschap | Standaard | Wat het is |
|---|---|---|
| `items` | `[]` | De opschriften, elk met een optionele `~letter~`. |
| `value` | `0` | Wat gekozen is; de betekenis is aan de subklasse (een bit per item, een index). |
| `sel` | `0` | Op welk item het toetsenbord staat. Het verplaatsen is geen kiezen. |
| `enable_mask` | `-1` | Een bit per item: een gewist bit maakt het grijs. |
| `tooltips` | `[]` | Eén per item, gelijklopend met `items`; `""` valt terug op de `tooltip` van het cluster. |
| `look` (stijl) | `auto` | De markeringen: `auto` volgt de applicatie, of een set bij naam. |

Delen: `::item`, `::mark` en `::shortcut`, met `:selected` (het item van het toetsenbord terwijl het de focus heeft)
en `:disabled`. Toetsen: Up/Down bewegen, Left/Right gaan een kolom verder, Home/End, Space schakelt om.

## Zie ook

- [`Cluster` in de bibliotheekreferentie](../../../reference/navml/widgets/dialog/cluster/cluster.md#cluster)
- [CheckBoxes](check-boxes.md) en [RadioButtons](radio-buttons.md), de twee van de bibliotheek
- [Control](control.md), zijn basisklasse
