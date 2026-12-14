<!-- source: 5cc31465d886 -->
# ChoiceField

Teksti, [ChoiceLine](choice-line.md) ja sen vaihtoehdot alas avaava `▐↓▌`-painike yhdellä rivillä:
[Field](field.md), jonka arvo voi olla vain yksi kiinteän luettelon vaihtoehdoista. Pelkkää merkintäkieltä, kolmen
widgetin `HorizontalLayout`.

![Kaksi valintakenttää valintaikkunassa, omistaja "root" ja ryhmä "staff"](../../en/widgets/shots/choice-field.svg)

## Merkintäkielellä

```nml
from navml.widgets.dialog.choice_field import ChoiceField
from navml.widgets.dialog.dialog import Dialog

#: Give a file to another user and group.
OwnerDialog(Dialog):
    modal_width: 44
    modal_height: 10
    title: "Owner"

    ChoiceField:
        id: owner
        y: 2
        anchors:
            left: 2
            right: 2
        label_text: "~O~wner"
        label_width: 8
        choices: ["root", "daemon", "www-data", "nobody"]

    ChoiceField:
        id: group
        y: 4
        anchors:
            left: 2
            right: 2
        label_text: "~G~roup"
        label_width: 8
        choices: ["root", "staff", "users"]
```

## Pythonilla

<!-- shot: 50x12 -->
```python
from navml.widgets.dialog.choice_field import ChoiceField
from navml.widgets.dialog.dialog import Dialog


def example() -> Dialog:
    dialog = Dialog(title="Owner", modal_width=44, modal_height=10)
    owner = ChoiceField(parent=dialog, x=2, y=2, width=40, label_text="~O~wner", label_width=8)
    owner.choices = ["root", "daemon", "www-data", "nobody"]
    owner.value = "root"
    group = ChoiceField(parent=dialog, x=2, y=4, width=40, label_text="~G~roup", label_width=8)
    group.choices = ["root", "staff", "users"]
    group.value = "staff"
    return dialog
```

`value` ja `choices` ovat rivin ja painikkeen ominaisuuksien aliaksia, joten kutsujan ei koskaan tarvitse kurottaa
sisälle: `dialog.owner.value`. Alias ulottuu kohteeseensa vasta, kun kenttä on rakentanut lapsensa, joten aseta ne
kentän luomisen jälkeen, ei konstruktorin avainsana-argumentteina.

## Ominaisuudet

| Ominaisuus | Oletus | Mikä se on |
|---|---|---|
| `label_text` | `""` | Teksti, jossa yksi `~A~`-kirjain, joka kohdistaa rivin. |
| `label_width` | `12` | Sarakkeet, jotka teksti vie ennen riviä. |
| `value` | `""` | Rivin teksti: yksi vaihtoehdoista `choices` tai se, millä rivi alustettiin. |
| `choices` | `[]` | Mitä painike avaa alas. |
| `key` | `""` | Mitä se muokkaa, nimeltä, sivulle, joka alustaa ja kerää kenttänsä. |

Se on yhden rivin korkuinen; älä kirjoita sen alle `height: 1`. Lapset ovat `caption`, `entry` ja `history`.

## Näppäimet

Kuten [ChoiceLine](choice-line.md)-rivin: jokainen näppäin paitsi Tab, Shift+Tab, Esc, Up, Down ja Alt+kirjain avaa
luettelon alas, ja tulostettava näppäin hakee siitä. Alt ja tekstin kirjain siirtävät näppäimistön riville.

## Katso myös

- [`ChoiceField` kirjastoviitteessä](../../../reference/navml/widgets/dialog/choice_field/choice_field.md#choicefield)
- [ChoiceLine](choice-line.md), [Field](field.md), [DropDown](drop-down.md)
- [Valintaikkunat ja ohjausobjektit](../09-dialogs-and-controls.md)
