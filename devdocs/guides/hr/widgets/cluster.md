<!-- source: 312ba75240ee -->
# Cluster

Ono što je zajedničko stupcu [potvrdnih okvira](check-boxes.md) i stupcu [izbornih gumba](radio-buttons.md), Turbo
Visionov `TCluster`: [Control](control.md) koja sama iscrtava svoje stavke, svaku kao natpis s oznakom ispred, kreće
se među njima strelicama i odgovara na slovo svake stavke. Izvedite podklasu za izbor s vlastitim pravilom; ono što
oznaka stavke pokazuje i što Space čini s njom jedina su razlika podklase.

![Dijaloški okvir u kojem se mogu odabrati dva od pet dodataka za pizzu; kad su dva odabrana, ostali su zasivljeni](../../en/widgets/shots/cluster.svg)

## U označavanju

Podklasa napisana u Pythonu postavlja se u označavanje kao i klasteri knjižnice, a `items` se prevode kao i njihovi:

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

Na njezino mjesto uvezite vlastitu klasu (`from myapp.picks import Picks`) kad bude u vlastitom modulu.

## U Pythonu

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

Ostalo radi osnovna klasa: strelice preskaču zasivljenu stavku, klik ili slovo ne odabiru je, a oznake dolaze iz
izgleda aplikacije (`[X]`, `(•)` ili okvirići). Klaster niži od svojih stavki nastavlja se u drugi stupac.

Selektor tipa podudara se po nazivu klase kroz cijelu hijerarhiju, pa `Cluster::item:disabled` već zasivljuje
stavke koje ne može odabrati; boje su njegove da ih dodijeli, ovdje bojama klastera dijaloškog okvira:

```nss
Picks                   { fg: $dialog-cluster-normal-fg; bg: $dialog-cluster-normal-bg }
Picks::item:selected    { fg: $dialog-cluster-selected-fg; bg: $dialog-cluster-selected-bg }
Picks::shortcut         { fg: $dialog-cluster-shortcut-fg }
```

Ako umjesto toga izvedete podklasu od `CheckBoxes`, nasljeđujete i njezin izgled.

## Što podklasa nadjačava

| Metoda | Odgovor osnovne klase | Što odlučuje |
|---|---|---|
| `chosen(index)` | `False` | Je li stavka uključena. |
| `toggle(index)` | ništa | Što čine Space, klik ili slovo stavke. |
| `mark_index(index)` | `1` ako je odabrana, inače `0` | Koju od pet oznaka pokazuje: `[ ]`, `[X]`, `[?]`, `( )`, `(•)`. |
| `mark_states(index)` | `{"checked": chosen}` | Stanja po kojima se stilizira dio `::mark`. |
| `item_enabled(index)` | njezin bit u `enable_mask` | Može li se odabrati. |

## Svojstva

| Svojstvo | Zadano | Što je |
|---|---|---|
| `items` | `[]` | Natpisi, svaki s neobaveznim `~letter~`. |
| `value` | `0` | Ono što je odabrano; značenje mu određuje podklasa (bit po stavci, indeks). |
| `sel` | `0` | Stavka na kojoj je tipkovnica. Pomicanje nije odabir. |
| `enable_mask` | `-1` | Bit po stavci: obrisan bit zasivljuje je. |
| `tooltips` | `[]` | Po jedan za svaku stavku, usklađeno s `items`; `""` se vraća na `tooltip` klastera. |
| `look` (stil) | `auto` | Oznake: `auto` slijedi aplikaciju, ili skup po nazivu. |

Dijelovi: `::item`, `::mark` i `::shortcut`, sa `:selected` (stavka tipkovnice dok je fokusiran) i `:disabled`.
Tipke: Up/Down pomiču, Left/Right pomiču za stupac, Home/End, Space uključuje i isključuje.

## Vidi također

- [`Cluster` u referentnom priručniku knjižnice](../../../reference/navml/widgets/dialog/cluster/cluster.md#cluster)
- [CheckBoxes](check-boxes.md) i [RadioButtons](radio-buttons.md), dva klastera knjižnice
- [Control](control.md), njegova osnovna klasa
