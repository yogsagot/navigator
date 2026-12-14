<!-- source: 312ba75240ee -->
# Cluster

To, co mají společné sloupec [zaškrtávacích polí](check-boxes.md) a sloupec [přepínačů](radio-buttons.md),
`TCluster` z Turbo Vision: [Control](control.md), který kreslí své položky sám, každou jako popisek se značkou
vpředu, pohybuje se mezi nimi šipkami a odpovídá na písmeno každé položky. Odvoďte od něj podtřídu pro volbu
s vlastním pravidlem; co ukazuje značka položky a co s ní udělá mezerník, je celý rozdíl podtřídy.

![Dialogové okno, kde lze vybrat dvě přísady z pěti; když jsou vybrány dvě, ostatní zešednou](../../en/widgets/shots/cluster.svg)

## Ve značkování

Podtřída napsaná v Pythonu se do značkování umisťuje jako skupiny z knihovny a její `items` se překládají stejně
jako jejich:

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

Až bude vaše třída ve vlastním modulu, importujte na tomto místě ji (`from myapp.picks import Picks`).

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

Zbytek udělá základní třída: šipky zašedlou položku přeskočí, kliknutí ani písmeno ji nevyberou a značky pocházejí
ze vzhledu aplikace (`[X]`, `(•)` nebo rámečky). Skupina nižší než počet jejích položek pokračuje do druhého sloupce.

Selektor typu odpovídá podle jména třídy v celé hierarchii, takže `Cluster::item:disabled` už položky, které nelze
vybrat, šedí; své barvy si ale dává sama, zde barvy skupin v dialogovém okně:

```nss
Picks                   { fg: $dialog-cluster-normal-fg; bg: $dialog-cluster-normal-bg }
Picks::item:selected    { fg: $dialog-cluster-selected-fg; bg: $dialog-cluster-selected-bg }
Picks::shortcut         { fg: $dialog-cluster-shortcut-fg }
```

Odvoďte místo toho podtřídu od `CheckBoxes` a zdědíte i jejich vzhled.

## Co podtřída přepisuje

| Metoda | Odpověď základní třídy | Co rozhoduje |
|---|---|---|
| `chosen(index)` | `False` | Zda je položka zapnutá. |
| `toggle(index)` | nic | Co udělá mezerník, kliknutí nebo písmeno položky. |
| `mark_index(index)` | `1`, je-li vybraná, jinak `0` | Kterou z pěti značek ukazuje: `[ ]`, `[X]`, `[?]`, `( )`, `(•)`. |
| `mark_states(index)` | `{"checked": chosen}` | Stavy, podle nichž se stylizuje část `::mark`. |
| `item_enabled(index)` | její bit v `enable_mask` | Zda ji lze vybrat. |

## Vlastnosti

| Vlastnost | Výchozí | Co to je |
|---|---|---|
| `items` | `[]` | Popisky, každý s volitelným `~letter~`. |
| `value` | `0` | Co je vybráno; jeho význam určuje podtřída (bit na položku, index). |
| `sel` | `0` | Na které položce je klávesnice. Přesun na ni není výběr. |
| `enable_mask` | `-1` | Bit na položku: vynulovaný bit ji zašedí. |
| `tooltips` | `[]` | Jeden na položku, souběžně s `items`; `""` se vrátí k `tooltip` celé skupiny. |
| `look` (styl) | `auto` | Značky: `auto` se řídí aplikací, nebo sada podle jména. |

Části: `::item`, `::mark` a `::shortcut`, se stavy `:selected` (položka klávesnice, když má skupina fokus)
a `:disabled`. Klávesy: Up/Down přesouvají, Left/Right přesouvají o sloupec, Home/End, mezerník přepíná.

## Viz také

- [`Cluster` v referenční příručce knihovny](../../../reference/navml/widgets/dialog/cluster/cluster.md#cluster)
- [CheckBoxes](check-boxes.md) a [RadioButtons](radio-buttons.md), dvě z knihovny
- [Control](control.md), jeho základní třída
