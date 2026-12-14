<!-- source: 312ba75240ee -->
# Cluster

Tas, kas kopīgs [izvēles rūtiņu](check-boxes.md) kolonnai un [radiopogu](radio-buttons.md) kolonnai, Turbo Vision
`TCluster`: [Control](control.md), kas pats zīmē savus vienumus, katru kā parakstu ar atzīmi priekšā, pārvietojas
starp tiem ar bultiņām un atbild uz katra vienuma burtu. Veidojiet tā apakšklasi izvēlei ar savu noteikumu; ko rāda
vienuma atzīme un ko ar to dara Space -- tajā ir visa apakšklases atšķirība.

![Dialogs, kurā var izvēlēties divas piedevas no piecām; kad izvēlētas divas, pārējās ir pelēkas](../../en/widgets/shots/cluster.svg)

## Iezīmēšanā

Python valodā rakstītu apakšklasi iezīmēšanā novieto tāpat kā bibliotēkas klasterus, un tās `items` tiek tulkoti
tāpat kā viņējie:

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

Kad jūsu klase ir atsevišķā modulī, importējiet to tās vietā (`from myapp.picks import Picks`).

## Python kodā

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

Pārējo paveic bāze: bultiņas pāriet pāri pelēkam vienumam, klikšķis vai burts to neizvēlas, un atzīmes nāk no
lietotnes izskata (`[X]`, `(•)` vai rūtiņas). Klasteris, kas ir īsāks par saviem vienumiem, turpinās otrā kolonnā.

Tipa selektors atbilst pēc klases nosaukuma visā hierarhijā, tāpēc `Cluster::item:disabled` jau padara pelēkus
vienumus, kurus tas nevar izvēlēties; tā krāsas tam jādod pašam, šeit dialoga klastera krāsās:

```nss
Picks                   { fg: $dialog-cluster-normal-fg; bg: $dialog-cluster-normal-bg }
Picks::item:selected    { fg: $dialog-cluster-selected-fg; bg: $dialog-cluster-selected-bg }
Picks::shortcut         { fg: $dialog-cluster-shortcut-fg }
```

Ja tā vietā veidosiet `CheckBoxes` apakšklasi, mantosiet arī tās izskatu.

## Ko apakšklase pārdefinē

| Metode | Bāzes atbilde | Ko tā nosaka |
|---|---|---|
| `chosen(index)` | `False` | Vai vienums ir ieslēgts. |
| `toggle(index)` | nekas | Ko dara Space, klikšķis vai vienuma burts. |
| `mark_index(index)` | `1`, ja izvēlēts, citādi `0` | Kuru no piecām atzīmēm tas rāda: `[ ]`, `[X]`, `[?]`, `( )`, `(•)`. |
| `mark_states(index)` | `{"checked": chosen}` | Stāvokļi, pēc kuriem stilizē daļu `::mark`. |
| `item_enabled(index)` | tā bits `enable_mask` | Vai to var izvēlēties. |

## Īpašības

| Īpašība | Noklusējums | Kas tā ir |
|---|---|---|
| `items` | `[]` | Paraksti, katrs ar neobligātu `~letter~`. |
| `value` | `0` | Kas izvēlēts; tā nozīmi nosaka apakšklase (bits katram vienumam, indekss). |
| `sel` | `0` | Uz kura vienuma ir tastatūra. Tā pārvietošana nav izvēlēšanās. |
| `enable_mask` | `-1` | Bits katram vienumam: notīrīts bits padara to pelēku. |
| `tooltips` | `[]` | Pa vienam katram vienumam, saskaņā ar `items`; `""` atgriežas pie klastera `tooltip`. |
| `look` (stils) | `auto` | Atzīmes: `auto` seko lietotnei, vai arī komplekts pēc nosaukuma. |

Daļas: `::item`, `::mark` un `::shortcut`, ar `:selected` (tastatūras vienums, kamēr ir fokusā) un `:disabled`.
Taustiņi: Up/Down pārvietojas, Left/Right pārvietojas pa kolonnu, Home/End, Space pārslēdz.

## Skatīt arī

- [`Cluster` bibliotēkas rokasgrāmatā](../../../reference/navml/widgets/dialog/cluster/cluster.md#cluster)
- [CheckBoxes](check-boxes.md) un [RadioButtons](radio-buttons.md), bibliotēkas divi klasteri
- [Control](control.md), tā bāze
