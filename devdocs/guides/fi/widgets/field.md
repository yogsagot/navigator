<!-- source: 42c4982f6bf9 -->
# Field

Teksti ja rivi, jonka se nimeää, vierekkäin, sekä valinnainen `▐↓▌`-painike, joka avaa alas aiemmin kirjoitetut
rivit: [Label](label.md), [InputLine](input-line.md) ja [History](history-list.md)-painike rivissä. Näin useimmat
valintaikkunat kysyvät yhden tekstirivin.

![Kaksi kenttää valintaikkunassa, ensimmäisessä historiapainike](../../en/widgets/shots/field.svg)

## Merkintäkielellä

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field

#: Connect to a server.
ConnectDialog(Dialog):
    modal_width: 50
    modal_height: 11
    title: "Connect"

    Field:
        id: host
        y: 2
        anchors:
            left: 2
            right: 2
        label_text: "~H~ost"
        label_width: 8
        history_id: "connect_host"

    Field:
        id: user
        y: 4
        anchors:
            left: 2
            right: 2
        label_text: "~U~ser"
        label_width: 8
```

Kenttä on yhden rivin korkuinen; älä kirjoita `height: 1`. Rivejä, jotka on kirjoitettu saman `history_id`-arvon
kenttiin, tarjoavat ne kaikki; OK tallentaa rivin, Cancel ei.

## Pythonilla

<!-- shot: 56x13 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field


def example() -> Dialog:
    dialog = Dialog(title="Connect", modal_width=50, modal_height=11)
    host = Field(parent=dialog, x=2, y=2, width=46, label_text="~H~ost", label_width=8,
                 history_id="connect_host")
    host.value = "example.org"
    user = Field(parent=dialog, x=2, y=4, width=46, label_text="~U~ser", label_width=8)
    user.choices = ["root", "juris"]          # a fixed list instead of a history
    return dialog
```

`value` ulottuu sisällä olevaan riviin (`field.entry.value`) kumpaankin suuntaan; lue se `accept()`-metodissa.

## Ominaisuudet

| Ominaisuus | Oletus | Mikä se on |
|---|---|---|
| `value` | `""` | Rivin teksti (`entry.value`-ominaisuuden alias). |
| `label_text` | `""` | Teksti, jossa on yksi `~A~`-jakso. |
| `label_width` | `12` | Sarakkeet, jotka teksti vie ennen rivin alkua. |
| `history_id` | `""` | Historia, johon rivi muistaa; nimetty historia näyttää `▐↓▌`-painikkeen, joka vie kolme saraketta. |
| `choices` | `[]` | Kiinteä luettelo, jonka painike avaa historian sijaan. |
| `key` | `""` | Mitä kenttä muokkaa, nimeltä, sivulle, joka antaa kentilleen alkuarvot ja kerää ne. |

Sen osilla on tunnisteet: `caption` (`Label`), `entry` (`InputLine`) ja `history` (painike).

## Näppäimet

| Näppäin | Mitä se tekee |
|---|---|
| Alt+kirjain | Siirtää näppäimistön riville, kun kirjain on se, jonka teksti merkitsee |
| Down | Avaa historian tai valinnat alas |

Kaikki muut näppäimet kuuluvat [InputLine](input-line.md)-riville.

## Katso myös

- [`Field` kirjastoviitteessä](../../../reference/navml/widgets/dialog/field/field.md#field)
- [InputLine](input-line.md), [Label](label.md), [HistoryList](history-list.md), [MaskedField](masked-field.md)
- [Valintaikkunat ja ohjausobjektit](../09-dialogs-and-controls.md)
