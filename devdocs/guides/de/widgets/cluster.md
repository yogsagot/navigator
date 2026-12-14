<!-- source: 312ba75240ee -->
# Cluster

Was eine Spalte von [Kontrollkästchen](check-boxes.md) und eine Spalte von [Optionsfeldern](radio-buttons.md)
gemeinsam haben, Turbo Visions `TCluster`: ein [Control](control.md), das seine Einträge selbst zeichnet, jeden eine
Beschriftung mit einer Markierung davor, sich mit den Pfeiltasten zwischen ihnen bewegt und auf den Buchstaben jedes
Eintrags antwortet. Leiten Sie davon ab für eine Auswahl mit einer eigenen Regel; was die Markierung eines Eintrags
zeigt und was Space mit ihm tut, ist der ganze Unterschied der Unterklasse.

![Ein Dialog, in dem zwei von fünf Belägen gewählt werden können; mit zweien gewählt sind die übrigen ausgegraut](../../en/widgets/shots/cluster.svg)

## In Markup

Eine in Python geschriebene Unterklasse wird im Markup wie die Cluster der Bibliothek platziert, ihre `items`
übersetzt wie deren:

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

Importieren Sie an ihrer Stelle Ihre eigene Klasse (`from myapp.picks import Picks`), sobald sie in einem eigenen
Modul liegt.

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

Den Rest erledigt die Basis: Die Pfeiltasten überspringen einen ausgegrauten Eintrag, ein Klick oder ein Buchstabe
nimmt keinen, und die Markierungen kommen aus dem Aussehen der Anwendung (`[X]`, `(•)` oder Kästchen). Ein Cluster,
der niedriger ist als seine Einträge, läuft in einer zweiten Spalte weiter.

Ein Typselektor passt über die ganze Hierarchie auf den Klassennamen, also graut `Cluster::item:disabled` die
Einträge, die er nicht nehmen kann, bereits aus; seine Farben gibt er selbst, hier in den Cluster-Farben des
Dialogs:

```nss
Picks                   { fg: $dialog-cluster-normal-fg; bg: $dialog-cluster-normal-bg }
Picks::item:selected    { fg: $dialog-cluster-selected-fg; bg: $dialog-cluster-selected-bg }
Picks::shortcut         { fg: $dialog-cluster-shortcut-fg }
```

Leiten Sie stattdessen von `CheckBoxes` ab, und Sie erben auch deren Aussehen.

## Was eine Unterklasse überschreibt

| Methode | Antwort der Basis | Was sie entscheidet |
|---|---|---|
| `chosen(index)` | `False` | Ob der Eintrag an ist. |
| `toggle(index)` | nichts | Was Space, ein Klick oder der Buchstabe des Eintrags tut. |
| `mark_index(index)` | `1` wenn gewählt, sonst `0` | Welche der fünf Markierungen er zeigt: `[ ]`, `[X]`, `[?]`, `( )`, `(•)`. |
| `mark_states(index)` | `{"checked": chosen}` | Die Zustände, nach denen der Teil `::mark` gestaltet wird. |
| `item_enabled(index)` | sein Bit in `enable_mask` | Ob er gewählt werden kann. |

## Eigenschaften

| Eigenschaft | Standard | Bedeutung |
|---|---|---|
| `items` | `[]` | Die Beschriftungen, jede mit einem optionalen `~letter~`. |
| `value` | `0` | Was gewählt ist; seine Bedeutung bestimmt die Unterklasse (ein Bit pro Eintrag, ein Index). |
| `sel` | `0` | Auf welchem Eintrag die Tastatur steht. Ihn zu bewegen ist kein Wählen. |
| `enable_mask` | `-1` | Ein Bit pro Eintrag: Ein gelöschtes Bit graut ihn aus. |
| `tooltips` | `[]` | Einer pro Eintrag, parallel zu `items`; `""` fällt auf den `tooltip` des Clusters zurück. |
| `look` (Stil) | `auto` | Die Markierungen: `auto` folgt der Anwendung, oder ein Satz nach Namen. |

Teile: `::item`, `::mark` und `::shortcut`, mit `:selected` (der Eintrag der Tastatur bei Fokus) und `:disabled`.
Tasten: Up/Down bewegen, Left/Right wechseln die Spalte, Home/End, Space schaltet um.

## Siehe auch

- [`Cluster` in der Bibliotheksreferenz](../../../reference/navml/widgets/dialog/cluster/cluster.md#cluster)
- [CheckBoxes](check-boxes.md) und [RadioButtons](radio-buttons.md), die beiden der Bibliothek
- [Control](control.md), seine Basis
