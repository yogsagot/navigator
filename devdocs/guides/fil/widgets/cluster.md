<!-- source: 312ba75240ee -->
# Cluster

Ang pagkakapareho ng isang column ng [mga check box](check-boxes.md) at isang column ng [mga radio button](radio-buttons.md), ang `TCluster` ng Turbo Vision: isang [Control](control.md) na nagpi-paint ng sarili nitong mga item, bawat isa ay caption na may marka sa unahan, gumagalaw sa pagitan ng mga ito gamit ang mga arrow at sumasagot sa titik ng bawat item. I-subclass ito para sa pagpipiliang may sariling patakaran; ang ipinapakita ng marka ng item at ang ginagawa ng Space dito ang tanging pagkakaiba ng subclass.

![Isang dialog box kung saan dalawa sa limang topping ang mapipili; kapag dalawa na ang napili, kulay-abo na ang iba](../../en/widgets/shots/cluster.svg)

## Sa markup

Ang subclass na isinulat sa Python ay inilalagay sa markup gaya ng mga cluster ng library, at isinasalin ang `items` gaya ng sa kanila:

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

I-import ang sarili mong class sa lugar nito (`from myapp.picks import Picks`) kapag nasa sarili na itong module.

## Sa Python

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

Ang base class ang gumagawa ng iba pa: nilalampasan ng mga arrow ang item na kulay-abo, hindi ito kinukuha ng click o ng titik, at ang mga marka ay galing sa itsura ng application (`[X]`, `(•)`, o mga kahon). Ang cluster na mas maikli kaysa sa mga item nito ay tumutuloy sa ikalawang column.

Tumutugma ang type selector ayon sa pangalan ng class sa buong hierarchy, kaya ginagawa nang kulay-abo ng `Cluster::item:disabled` ang mga item na hindi nito makukuha; ang mga kulay nito ay sarili nitong ibibigay, dito sa mga kulay ng cluster ng dialog box:

```nss
Picks                   { fg: $dialog-cluster-normal-fg; bg: $dialog-cluster-normal-bg }
Picks::item:selected    { fg: $dialog-cluster-selected-fg; bg: $dialog-cluster-selected-bg }
Picks::shortcut         { fg: $dialog-cluster-shortcut-fg }
```

Kung `CheckBoxes` ang i-subclass mo, mamanahin mo rin ang itsura nito.

## Ang ino-override ng subclass

| Method | Sagot ng base class | Ang pinagpapasyahan nito |
|---|---|---|
| `chosen(index)` | `False` | Kung naka-on ang item. |
| `toggle(index)` | wala | Ang ginagawa ng Space, ng click o ng titik ng item. |
| `mark_index(index)` | `1` kung napili, kung hindi ay `0` | Alin sa limang marka ang ipinapakita nito: `[ ]`, `[X]`, `[?]`, `( )`, `(•)`. |
| `mark_states(index)` | `{"checked": chosen}` | Ang mga state na batayan ng style ng part na `::mark`. |
| `item_enabled(index)` | ang bit nito sa `enable_mask` | Kung mapipili ito. |

## Mga property

| Property | Default | Ano ito |
|---|---|---|
| `items` | `[]` | Ang mga caption, bawat isa ay may opsyonal na `~letter~`. |
| `value` | `0` | Ang napili; ang subclass ang nagpapasya ng kahulugan nito (isang bit bawat item, isang index). |
| `sel` | `0` | Kung aling item ang kinaroroonan ng keyboard. Ang paglipat dito ay hindi pagpili. |
| `enable_mask` | `-1` | Isang bit bawat item: ginagawang kulay-abo ng bit na naka-clear ang item. |
| `tooltips` | `[]` | Isa bawat item, kasabay ng `items`; ang `""` ay bumabalik sa `tooltip` ng cluster. |
| `look` (style) | `auto` | Ang mga marka: sinusunod ng `auto` ang application, o isang set ayon sa pangalan. |

Mga part: `::item`, `::mark` at `::shortcut`, na may `:selected` (ang item ng keyboard habang may focus) at `:disabled`. Mga key: gumagalaw ang Up/Down, lumilipat ng column ang Left/Right, Home/End, nagto-toggle ang Space.

## Tingnan din

- [`Cluster` sa sanggunian ng library](../../../reference/navml/widgets/dialog/cluster/cluster.md#cluster)
- [CheckBoxes](check-boxes.md) at [RadioButtons](radio-buttons.md), ang dalawa ng library
- [Control](control.md), ang base class nito
