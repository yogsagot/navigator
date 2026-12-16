<!-- source: 312ba75240ee -->
# Cluster

Tys, kas kopeigs [atzeimes lauku](check-boxes.md) kolonai i [izlūsis pogu](radio-buttons.md) kolonai, Turbo Vision `TCluster`: [Control](control.md), kura poša zeimej sovus elementus, kotru kai parakstu ar zeimi prīškā, puorvītojās storp jim ar bultom i atbiļd iz kotra elementa burtu. Taisit nu juo apakšklasi izvielei ar sovu nūteikumu; tys, kū ruoda elementa zeime i kū ar jū dora Space, ir vysa apakšklasis atškireiba.

![Dialogs, kurā var izavieleit divys pīdavys nu pīcom; kod divys izavieliejuos, puorejuos ir palākys](../../en/widgets/shots/cluster.svg)

## Īzeimēšonā

Python raksteitu apakšklasi īzeimēšonā līk taipat kai bibliotekys klasterus, i `items` tulkoj taipat kai jūs:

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

Kod juosu klase ir sovā modulī, importējit jū taiņ vītā (`from myapp.picks import Picks`).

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

Puorejū dora bazis klase: bultys puorlec palākam elementam, klikšķs voi burts jū napajem, i zeimis nuok nu lītuotnis izskata (`[X]`, `(•)` voi lūdzeņi). Klasters, kurs ir eisuoks par sovim elementim, turpynojās ūtrā kolonā.

Tipa selektors sakreit piec klasis vuorda pa vysu hierarhiju, tuopēc `Cluster::item:disabled` jau padora palākus elementus, kurus jis navar pajimt; juo kruosys jam juodūd pošam, itymā gadīnī dialoga klasteru kruosuos:

```nss
Picks                   { fg: $dialog-cluster-normal-fg; bg: $dialog-cluster-normal-bg }
Picks::item:selected    { fg: $dialog-cluster-selected-fg; bg: $dialog-cluster-selected-bg }
Picks::shortcut         { fg: $dialog-cluster-shortcut-fg }
```

Ka apakšklasi taisit nu `CheckBoxes`, jius mantojat ari juo izskatu.

## Kū apakšklase puorrakstoj

| Metode | Bazis klasis atbiļde | Kū jei izškir |
|---|---|---|
| `chosen(index)` | `False` | Voi elements ir īslāgts. |
| `toggle(index)` | nikas | Kū dora Space, klikšķs voi elementa burts. |
| `mark_index(index)` | `1`, ka izavielāts, cytaiž `0` | Kuru nu pīcom zeimem jis ruoda: `[ ]`, `[X]`, `[?]`, `( )`, `(•)`. |
| `mark_states(index)` | `{"checked": chosen}` | Stuovūkli, piec kurim teik stilizāta daļa `::mark`. |
| `item_enabled(index)` | juo `enable_mask` bits | Voi jū var izavieleit. |

## Eipašeibys

| Eipašeiba | Nūklusiejums | Kas tys ir |
|---|---|---|
| `items` | `[]` | Paraksti, kotrs ar naobligatu `~letter~`. |
| `value` | `0` | Kas izavielāts; juo nūzeime ir apakšklasis zinā (bits kotram elementam, indekss). |
| `sel` | `0` | Iz kura elementa ir tastatura. Juo puorvītuošona nav izviele. |
| `enable_mask` | `-1` | Bits kotram elementam: nūteireits bits padora jū palāku. |
| `tooltips` | `[]` | Vīns kotram elementam, saskaņā ar `items`; `""` atsagrīž pi klastera `tooltip`. |
| `look` (stils) | `auto` | Zeimis: `auto` sekoj lītuotnei, voi kūpa piec vuorda. |

Daļys: `::item`, `::mark` i `::shortcut`, ar `:selected` (tastaturys elements, kamār jam ir fokuss) i `:disabled`. Tausteni: Up/Down puorvītoj, Left/Right puorvītoj par kolonu, Home/End, Space puorslādz.

## Verīs ari

- [`Cluster` bibliotekys rūkysgruomotā](../../../reference/navml/widgets/dialog/cluster/cluster.md#cluster)
- [CheckBoxes](check-boxes.md) i [RadioButtons](radio-buttons.md), bibliotekys divi
- [Control](control.md), juo bazis klase
