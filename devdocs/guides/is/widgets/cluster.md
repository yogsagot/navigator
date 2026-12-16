<!-- source: 312ba75240ee -->
# Cluster

Það sem dálkur af [gátreitum](check-boxes.md) og dálkur af [valhnöppum](radio-buttons.md) eiga sameiginlegt,
`TCluster` úr Turbo Vision: [Control](control.md) sem teiknar sín eigin atriði, hvert þeirra yfirskrift með merki
fyrir framan, færir sig milli þeirra með örvalyklunum og svarar staf hvers atriðis. Gerðu undirklasa af honum fyrir
val með eigin reglu; það sem merki atriðis sýnir og það sem Space gerir við það er allur munurinn á undirklösunum.

![Svargluggi þar sem velja má tvö álegg af fimm; þegar tvö eru valin eru hin grá](../../en/widgets/shots/cluster.svg)

## Í ívafi

Undirklasi skrifaður í Python er settur í ívaf eins og klasar forritasafnsins, og `items` hans eru þýdd eins og
þeirra:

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

Flyttu inn þinn eigin klasa í hans stað (`from myapp.picks import Picks`) þegar hann er kominn í eigin einingu.

## Í Python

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

Grunnklasinn sér um afganginn: örvalyklarnir hoppa yfir grátt atriði, smellur eða stafur velur það ekki, og merkin
koma úr útliti forritsins (`[X]`, `(•)` eða kassar). Cluster sem er styttri en atriðin heldur áfram í öðrum dálki.

Tegundarveljari passar við klasanafn í öllu erfðatrénu, svo að `Cluster::item:disabled` gerir þegar grá þau atriði
sem ekki má velja; litirnir eru hans að gefa, hér í litum svargluggans fyrir þyrpingar:

```nss
Picks                   { fg: $dialog-cluster-normal-fg; bg: $dialog-cluster-normal-bg }
Picks::item:selected    { fg: $dialog-cluster-selected-fg; bg: $dialog-cluster-selected-bg }
Picks::shortcut         { fg: $dialog-cluster-shortcut-fg }
```

Gerðu frekar undirklasa af `CheckBoxes` og þá erfir þú útlit hans líka.

## Það sem undirklasi yfirskrifar

| Aðferð | Svar grunnklasans | Hvað hún ákveður |
|---|---|---|
| `chosen(index)` | `False` | Hvort kveikt er á atriðinu. |
| `toggle(index)` | ekkert | Hvað Space, smellur eða stafur atriðisins gerir. |
| `mark_index(index)` | `1` ef valið, annars `0` | Hvert af merkjunum fimm það sýnir: `[ ]`, `[X]`, `[?]`, `( )`, `(•)`. |
| `mark_states(index)` | `{"checked": chosen}` | Ástöndin sem stíll hlutans `::mark` fer eftir. |
| `item_enabled(index)` | bitinn þess í `enable_mask` | Hvort það má velja. |

## Eiginleikar

| Eiginleiki | Sjálfgefið | Hvað hann er |
|---|---|---|
| `items` | `[]` | Yfirskriftirnar, hver með valfrjálsum `~letter~`. |
| `value` | `0` | Það sem er valið; merkingin er undirklasans (biti fyrir hvert atriði, vísir). |
| `sel` | `0` | Atriðið sem lyklaborðið er á. Að færa það er ekki að velja. |
| `enable_mask` | `-1` | Biti fyrir hvert atriði: hreinsaður biti gerir það grátt. |
| `tooltips` | `[]` | Ein fyrir hvert atriði, samstiga `items`; `""` fellur aftur á `tooltip` þyrpingarinnar. |
| `look` (stíll) | `auto` | Merkin: `auto` fylgir forritinu, eða sett eftir nafni. |

Hlutar: `::item`, `::mark` og `::shortcut`, með `:selected` (atriði lyklaborðsins meðan fókus er á þyrpingunni) og
`:disabled`. Lyklar: Up/Down færa, Left/Right færa um dálk, Home/End, Space víxlar.

## Sjá einnig

- [`Cluster` í uppflettiriti forritasafns](../../../reference/navml/widgets/dialog/cluster/cluster.md#cluster)
- [CheckBoxes](check-boxes.md) og [RadioButtons](radio-buttons.md), tveir klasar forritasafnsins
- [Control](control.md), grunnklasi hans
