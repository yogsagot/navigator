<!-- source: 312ba75240ee -->
# Cluster

See, mis on ühist [märkeruutude](check-boxes.md) veerul ja [raadionuppude](radio-buttons.md) veerul, Turbo Visioni
`TCluster`: [Control](control.md), mis joonistab ise oma elemendid, igaüks pealdis märgiga ees, liigub nende vahel
nooleklahvidega ja vastab iga elemendi tähele. Tehke sellest alamklass valiku jaoks, millel on oma reegel; see, mida
elemendi märk näitab ja mida tühik sellega teeb, ongi kogu alamklassi erinevus.

![Dialoogiaken, kus viiest lisandist saab valida kaks; kahe valitu korral on ülejäänud hallid](../../en/widgets/shots/cluster.svg)

## Märgistuses

Pythonis kirjutatud alamklass paigutatakse märgistusse nagu teegi klastrid, ja `items` tõlgitakse samamoodi nagu
nende omad:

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

Kui teie klass on omaette moodulis, importige see selle asemele (`from myapp.picks import Picks`).

## Pythonis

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

Ülejäänu teeb baasklass: nooled lähevad hallist elemendist üle, klõps või täht seda ei vali, ja märgid tulevad
rakenduse välimusest (`[X]`, `(•)` või kastid). Klaster, mis on oma elementidest lühem, jätkub teises veerus.

Tüübiselektor sobitub klassinime järgi kogu hierarhias, nii et `Cluster::item:disabled` muudab juba hallideks
elemendid, mida see võtta ei saa; värvid peab klaster ise andma, siin dialoogi klastrivärvides:

```nss
Picks                   { fg: $dialog-cluster-normal-fg; bg: $dialog-cluster-normal-bg }
Picks::item:selected    { fg: $dialog-cluster-selected-fg; bg: $dialog-cluster-selected-bg }
Picks::shortcut         { fg: $dialog-cluster-shortcut-fg }
```

Kui teete alamklassi hoopis klassist `CheckBoxes`, pärite ka selle välimuse.

## Mida alamklass üle kirjutab

| Meetod | Baasklassi vastus | Mida see otsustab |
|---|---|---|
| `chosen(index)` | `False` | Kas element on sisse lülitatud. |
| `toggle(index)` | mitte midagi | Mida teeb tühik, klõps või elemendi täht. |
| `mark_index(index)` | `1`, kui valitud, muidu `0` | Millist viiest märgist see näitab: `[ ]`, `[X]`, `[?]`, `( )`, `(•)`. |
| `mark_states(index)` | `{"checked": chosen}` | Olekud, mille järgi osa `::mark` stiili saab. |
| `item_enabled(index)` | selle bitt maskis `enable_mask` | Kas seda saab valida. |

## Omadused

| Omadus | Vaikimisi | Mis see on |
|---|---|---|
| `items` | `[]` | Pealdised, igaühes valikuline `~letter~`. |
| `value` | `0` | Mis on valitud; selle tähendus on alamklassi otsustada (bitt elemendi kohta, indeks). |
| `sel` | `0` | Millisel elemendil klaviatuur on. Selle liigutamine ei ole valimine. |
| `enable_mask` | `-1` | Bitt elemendi kohta: nullitud bitt muudab elemendi halliks. |
| `tooltips` | `[]` | Üks elemendi kohta, kooskõlas loendiga `items`; `""` kasutab klastri vihjet `tooltip`. |
| `look` (stiil) | `auto` | Märgid: `auto` järgib rakendust, muidu komplekt nime järgi. |

Osad: `::item`, `::mark` ja `::shortcut`, olekutega `:selected` (klaviatuuri element, kui klastril on fookus) ja
`:disabled`. Klahvid: Up/Down liiguvad, Left/Right liiguvad veeru võrra, Home/End, tühik lülitab.

## Vaata ka

- [`Cluster` teegi teatmikus](../../../reference/navml/widgets/dialog/cluster/cluster.md#cluster)
- [CheckBoxes](check-boxes.md) ja [RadioButtons](radio-buttons.md), teegi kaks klastrit
- [Control](control.md), selle baasklass
