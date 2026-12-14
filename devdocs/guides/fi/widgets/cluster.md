<!-- source: 312ba75240ee -->
# Cluster

Se, mikä [valintaruutujen](check-boxes.md) sarakkeella ja [valintapainikkeiden](radio-buttons.md) sarakkeella on
yhteistä, Turbo Visionin `TCluster`: [Control](control.md), joka piirtää omat kohtansa, kukin teksti ja sen edessä
merkki, liikkuu niiden välillä nuolinäppäimillä ja vastaa jokaisen kohdan kirjaimeen. Tee siitä aliluokka
valinnalle, jolla on oma sääntönsä; se, mitä kohdan merkki näyttää ja mitä välilyönti sille tekee, on aliluokan koko
ero.

![Valintaikkuna, jossa viidestä täytteestä voi valita kaksi; kun kaksi on valittu, loput ovat harmaina](../../en/widgets/shots/cluster.svg)

## Merkintäkielellä

Pythonilla kirjoitettu aliluokka sijoitetaan merkintäkieleen kuten kirjaston omat ryhmät, ja sen `items` käännetään
kuten niidenkin:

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

Tuo oma luokkasi sen tilalle (`from myapp.picks import Picks`), kun se on omassa moduulissaan.

## Pythonilla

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

Kantaluokka hoitaa loput: nuolinäppäimet ohittavat harmaan kohdan, napsautus tai kirjain ei valitse sitä, ja merkit
tulevat sovelluksen ulkoasusta (`[X]`, `(•)` tai ruudut). Ryhmä, joka on kohtiaan matalampi, jatkuu toiseen
sarakkeeseen.

Tyyppivalitsin vertaa luokan nimeä koko hierarkiassa, joten `Cluster::item:disabled` harmaannuttaa jo kohdat, joita
ryhmä ei voi valita; sen värit se antaa itse, tässä valintaikkunan ryhmien väreillä:

```nss
Picks                   { fg: $dialog-cluster-normal-fg; bg: $dialog-cluster-normal-bg }
Picks::item:selected    { fg: $dialog-cluster-selected-fg; bg: $dialog-cluster-selected-bg }
Picks::shortcut         { fg: $dialog-cluster-shortcut-fg }
```

Peri sen sijaan `CheckBoxes`, niin saat myös sen ulkoasun.

## Mitä aliluokka korvaa

| Metodi | Kantaluokan vastaus | Mitä se ratkaisee |
|---|---|---|
| `chosen(index)` | `False` | Onko kohta valittuna. |
| `toggle(index)` | ei mitään | Mitä välilyönti, napsautus tai kohdan kirjain tekee. |
| `mark_index(index)` | `1` jos valittu, muuten `0` | Minkä viidestä merkistä se näyttää: `[ ]`, `[X]`, `[?]`, `( )`, `(•)`. |
| `mark_states(index)` | `{"checked": chosen}` | Tilat, joiden mukaan `::mark`-osa muotoillaan. |
| `item_enabled(index)` | sen `enable_mask`-bitti | Voiko sen valita. |

## Ominaisuudet

| Ominaisuus | Oletus | Mikä se on |
|---|---|---|
| `items` | `[]` | Tekstit, kussakin valinnainen `~letter~`. |
| `value` | `0` | Mitä on valittu; merkityksen päättää aliluokka (bitti kohtaa kohden, indeksi). |
| `sel` | `0` | Missä kohdassa näppäimistö on. Siirtäminen ei ole valitsemista. |
| `enable_mask` | `-1` | Bitti kohtaa kohden: nollattu bitti harmaannuttaa kohdan. |
| `tooltips` | `[]` | Yksi kohtaa kohden, samassa tahdissa kuin `items`; `""` käyttää ryhmän omaa vihjettä `tooltip`. |
| `look` (tyyli) | `auto` | Merkit: `auto` seuraa sovellusta, tai joukko nimeltä. |

Osat: `::item`, `::mark` ja `::shortcut`, tiloilla `:selected` (näppäimistön kohta kohdistettuna) ja `:disabled`.
Näppäimet: Up/Down liikkuvat, Left/Right siirtävät sarakkeen verran, Home/End, välilyönti vaihtaa tilaa.

## Katso myös

- [`Cluster` kirjastoviitteessä](../../../reference/navml/widgets/dialog/cluster/cluster.md#cluster)
- [CheckBoxes](check-boxes.md) ja [RadioButtons](radio-buttons.md), kirjaston kaksi ryhmää
- [Control](control.md), sen kantaluokka
