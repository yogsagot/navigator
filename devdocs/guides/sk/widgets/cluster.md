<!-- source: 312ba75240ee -->
# Cluster

To, čo majú spoločné stĺpec [začiarkavacích políčok](check-boxes.md) a stĺpec [prepínačov](radio-buttons.md),
`TCluster` z Turbo Vision: [Control](control.md), ktorý sám kreslí svoje položky, každú ako popis so značkou pred ním,
pohybuje sa medzi nimi šípkami a reaguje na písmeno každej položky. Odvoďte od neho podtriedu pre voľbu s vlastným
pravidlom; to, čo ukazuje značka položky a čo s ňou urobí Space, je celý rozdiel podtriedy.

![Dialógové okno, v ktorom sa dajú vybrať dve prísady z piatich; keď sú vybrané dve, ostatné sú sivé](../../en/widgets/shots/cluster.svg)

## V značkovaní

Podtrieda napísaná v Pythone sa do značkovania umiestňuje ako zoskupenia knižnice, `items` sa prekladajú ako ich:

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

Keď je vaša vlastná trieda vo vlastnom module, importujte ju na jej miesto (`from myapp.picks import Picks`).

## V Pythone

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

Zvyšok urobí základná trieda: šípky preskočia sivú položku, kliknutie ani písmeno ju nevyberie a značky pochádzajú
zo vzhľadu aplikácie (`[X]`, `(•)` alebo rámčeky). Zoskupenie nižšie, než je počet jeho položiek, pokračuje do
druhého stĺpca.

Typový selektor sa zhoduje podľa názvu triedy v celej hierarchii, takže `Cluster::item:disabled` už zošedí položky,
ktoré nemôže vybrať; jeho farby sú na ňom, tu vo farbách zoskupenia dialógového okna:

```nss
Picks                   { fg: $dialog-cluster-normal-fg; bg: $dialog-cluster-normal-bg }
Picks::item:selected    { fg: $dialog-cluster-selected-fg; bg: $dialog-cluster-selected-bg }
Picks::shortcut         { fg: $dialog-cluster-shortcut-fg }
```

Ak namiesto toho odvodíte podtriedu od `CheckBoxes`, zdedíte aj jeho vzhľad.

## Čo podtrieda prepisuje

| Metóda | Odpoveď základnej triedy | Čo rozhoduje |
|---|---|---|
| `chosen(index)` | `False` | Či je položka zapnutá. |
| `toggle(index)` | nič | Čo urobí Space, kliknutie alebo písmeno položky. |
| `mark_index(index)` | `1`, ak je vybraná, inak `0` | Ktorú z piatich značiek ukazuje: `[ ]`, `[X]`, `[?]`, `( )`, `(•)`. |
| `mark_states(index)` | `{"checked": chosen}` | Stavy, podľa ktorých sa štýluje časť `::mark`. |
| `item_enabled(index)` | jej bit v `enable_mask` | Či sa dá vybrať. |

## Vlastnosti

| Vlastnosť | Predvolená hodnota | Čo to je |
|---|---|---|
| `items` | `[]` | Popisy, každý s voliteľným `~letter~`. |
| `value` | `0` | Čo je vybrané; jeho význam určuje podtrieda (bit na položku, index). |
| `sel` | `0` | Na ktorej položke je klávesnica. Presunúť ju neznamená vybrať. |
| `enable_mask` | `-1` | Bit na položku: vynulovaný bit ju zošedí. |
| `tooltips` | `[]` | Jedna na položku, súbežne s `items`; `""` použije `tooltip` zoskupenia. |
| `look` (štýl) | `auto` | Značky: `auto` sa riadi aplikáciou, alebo sada podľa názvu. |

Časti: `::item`, `::mark` a `::shortcut`, so `:selected` (položka klávesnice, keď má fokus) a `:disabled`.
Klávesy: Up/Down presúvajú, Left/Right presúvajú o stĺpec, Home/End, Space prepína.

## Pozri tiež

- [`Cluster` v referenčnej príručke knižnice](../../../reference/navml/widgets/dialog/cluster/cluster.md#cluster)
- [CheckBoxes](check-boxes.md) a [RadioButtons](radio-buttons.md), dve z knižnice
- [Control](control.md), jeho základná trieda
