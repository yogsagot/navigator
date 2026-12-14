<!-- source: 312ba75240ee -->
# Cluster

Kar imata skupnega stolpec [potrditvenih polj](check-boxes.md) in stolpec [izbirnih gumbov](radio-buttons.md),
`TCluster` iz Turbo Visiona: [Control](control.md), ki sam riše svoje elemente, vsakega kot napis z oznako spredaj, se
med njimi premika s puščicami in se odziva na črko vsakega elementa. Napravite podrazred za izbiro z lastnim
pravilom; kaj kaže oznaka elementa in kaj z njim naredi preslednica, je vsa razlika podrazreda.

![Pogovorno okno, v katerem lahko izberete dva od petih dodatkov; ko sta izbrana dva, so ostali sivi](../../en/widgets/shots/cluster.svg)

## V oznakah

Podrazred, napisan v Pythonu, se v oznake postavi kot skupine iz knjižnice, njegovi `items` pa se prevedejo kot
njihovi:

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

Ko je vaš razred v lastnem modulu, ga uvozite na njegovo mesto (`from myapp.picks import Picks`).

## V Pythonu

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

Osnovni razred naredi vse ostalo: puščice preskočijo sivi element, klik ali črka ga ne izbereta, oznake pa pridejo
iz videza aplikacije (`[X]`, `(•)` ali okvirčki). Skupina, nižja od števila svojih elementov, se nadaljuje v drugi
stolpec.

Izbirnik tipa ujema po imenu razreda prek celotne hierarhije, zato `Cluster::item:disabled` že posivi elemente, ki
jih ne more izbrati; svoje barve mora dati sam, tukaj v barvah skupin pogovornega okna:

```nss
Picks                   { fg: $dialog-cluster-normal-fg; bg: $dialog-cluster-normal-bg }
Picks::item:selected    { fg: $dialog-cluster-selected-fg; bg: $dialog-cluster-selected-bg }
Picks::shortcut         { fg: $dialog-cluster-shortcut-fg }
```

Če namesto tega napravite podrazred razreda `CheckBoxes`, podedujete tudi njegov videz.

## Kaj podrazred prepiše

| Metoda | Odgovor osnovnega razreda | Kaj odloča |
|---|---|---|
| `chosen(index)` | `False` | Ali je element vklopljen. |
| `toggle(index)` | nič | Kaj naredijo preslednica, klik ali črka elementa. |
| `mark_index(index)` | `1`, če je izbran, sicer `0` | Katero od petih oznak kaže: `[ ]`, `[X]`, `[?]`, `( )`, `(•)`. |
| `mark_states(index)` | `{"checked": chosen}` | Stanja, po katerih se oblikuje del `::mark`. |
| `item_enabled(index)` | njegov bit v `enable_mask` | Ali ga je mogoče izbrati. |

## Lastnosti

| Lastnost | Privzeto | Kaj je |
|---|---|---|
| `items` | `[]` | Napisi, vsak z neobvezno `~črko~`. |
| `value` | `0` | Kaj je izbrano; pomen določi podrazred (bit na element, indeks). |
| `sel` | `0` | Na katerem elementu je tipkovnica. Premik ni izbira. |
| `enable_mask` | `-1` | En bit na element: počiščen bit ga posivi. |
| `tooltips` | `[]` | En na element, vzporedno z `items`; `""` se vrne na `tooltip` skupine. |
| `look` (slog) | `auto` | Oznake: `auto` sledi aplikaciji, sicer nabor po imenu. |

Deli: `::item`, `::mark` in `::shortcut`, s stanjema `:selected` (element tipkovnice, ko ima skupina fokus) in
`:disabled`. Tipke: Up/Down premikata, Left/Right premakneta za stolpec, Home/End, preslednica preklopi.

## Glejte tudi

- [`Cluster` v referenčnem priročniku knjižnice](../../../reference/navml/widgets/dialog/cluster/cluster.md#cluster)
- [CheckBoxes](check-boxes.md) in [RadioButtons](radio-buttons.md), dva iz knjižnice
- [Control](control.md), njegov osnovni razred
