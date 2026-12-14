<!-- source: 312ba75240ee -->
# Cluster

Tai, kas bendra [žymimųjų langelių](check-boxes.md) stulpeliui ir [perjungiklių](radio-buttons.md) stulpeliui,
Turbo Vision `TCluster`: [Control](control.md), kuris pats piešia savo elementus (kiekvienas yra antraštė su žyme
priekyje), juda tarp jų rodyklėmis ir atsiliepia į kiekvieno elemento raidę. Paveldėkite iš jo pasirinkimui su savo
taisykle; tai, ką rodo elemento žymė ir ką su juo daro Space, yra visas poklasio skirtumas.

![Dialogo langas, kuriame galima pasirinkti du priedus iš penkių; pasirinkus du, kiti papilkėja](../../en/widgets/shots/cluster.svg)

## Žymėjime

Python kalba parašytas poklasis žymėjime dedamas kaip bibliotekos grupės, o jo `items` verčiami taip pat, kaip
jų:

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

Kai jūsų klasė atsidurs atskirame modulyje, importuokite ją jos vietoje (`from myapp.picks import Picks`).

## Python kalba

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

Visa kita padaro bazinė klasė: rodyklės praleidžia papilkėjusį elementą, spustelėjimas ar raidė jo nepasirenka, o
žymės imamos iš programos išvaizdos (`[X]`, `(•)` arba langeliai). Grupė, žemesnė už savo elementų skaičių, tęsiasi
antrame stulpelyje.

Tipo selektorius atitinka pagal klasės pavadinimą visoje hierarchijoje, todėl `Cluster::item:disabled` jau pilkina
elementus, kurių pasirinkti negalima; spalvas jis turi duoti pats, čia dialogo lango grupių spalvomis:

```nss
Picks                   { fg: $dialog-cluster-normal-fg; bg: $dialog-cluster-normal-bg }
Picks::item:selected    { fg: $dialog-cluster-selected-fg; bg: $dialog-cluster-selected-bg }
Picks::shortcut         { fg: $dialog-cluster-shortcut-fg }
```

Paveldėkite iš `CheckBoxes` ir perimsite ir jo išvaizdą.

## Ką perrašo poklasis

| Metodas | Bazinės klasės atsakymas | Ką jis nusprendžia |
|---|---|---|
| `chosen(index)` | `False` | Ar elementas įjungtas. |
| `toggle(index)` | nieko | Ką daro Space, spustelėjimas ar elemento raidė. |
| `mark_index(index)` | `1`, jei pasirinktas, kitaip `0` | Kurią iš penkių žymių jis rodo: `[ ]`, `[X]`, `[?]`, `( )`, `(•)`. |
| `mark_states(index)` | `{"checked": chosen}` | Būsenos, pagal kurias stilizuojama dalis `::mark`. |
| `item_enabled(index)` | jo `enable_mask` bitas | Ar jį galima pasirinkti. |

## Savybės

| Savybė | Numatytoji reikšmė | Kas tai yra |
|---|---|---|
| `items` | `[]` | Antraštės, kiekviena su nebūtina `~letter~`. |
| `value` | `0` | Kas pasirinkta; ką tai reiškia, sprendžia poklasis (bitas elementui, indeksas). |
| `sel` | `0` | Ant kurio elemento yra klaviatūra. Perkelti ją nėra tas pats, kas pasirinkti. |
| `enable_mask` | `-1` | Bitas kiekvienam elementui: išvalytas bitas jį pilkina. |
| `tooltips` | `[]` | Po vieną kiekvienam elementui, lygiagrečiai su `items`; `""` grįžta prie grupės `tooltip`. |
| `look` (stilius) | `auto` | Žymės: `auto` seka programą, arba rinkinys pagal pavadinimą. |

Dalys: `::item`, `::mark` ir `::shortcut`, su `:selected` (klaviatūros elementas, kai fokusas grupėje) ir
`:disabled`. Klavišai: Up/Down juda, Left/Right pereina į kitą stulpelį, Home/End, Space perjungia.

## Taip pat žr.

- [`Cluster` bibliotekos žinyne](../../../reference/navml/widgets/dialog/cluster/cluster.md#cluster)
- [CheckBoxes](check-boxes.md) ir [RadioButtons](radio-buttons.md), dvi bibliotekos grupės
- [Control](control.md), jo bazinė klasė
