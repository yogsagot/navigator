<!-- source: 9e5d10a7bc22 -->
# GroupBox

Otsikollinen yksinkertainen kehys toisiinsa liittyvien ohjausobjektien ympärillä, kuten DOS Navigatorin System
Information piirsi ruutunsa: Turbo Visionin kehystetty näkymä, jonka ylärivillä on teksti. Se ei koskaan ota
näppäimistöä; sen sisällä olevat ohjausobjektit ottavat.

![Ryhmäruutu, jonka otsikko on Options, kahden valintaruudun ympärillä](../../en/widgets/shots/group-box.svg)

## Merkintäkielellä

Lapset sijoitetaan ruudun omiin koordinaatteihin; kehys vie uloimman rivin ja sarakkeen kummaltakin puolelta, joten
ensimmäinen vapaa solu on `x: 1`, `y: 1`.

```nml
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.group_box import GroupBox

#: Choose how to search.
SearchDialog(Dialog):
    modal_width: 40
    modal_height: 10
    title: "Search"

    GroupBox:
        x: 2
        y: 2
        height: 4
        anchors:
            right: 2
        title: "~O~ptions"

        CheckBoxes:
            id: options
            x: 1
            y: 1
            height: 2
            anchors:
                right: 1
            items: ["~C~ase sensitive", "~W~hole words"]
```

## Pythonilla

<!-- shot: 44x12 -->
```python
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.group_box import GroupBox


def example() -> Dialog:
    dialog = Dialog(title="Search", modal_width=40, modal_height=10)
    box = GroupBox(parent=dialog, x=2, y=2, width=36, height=4, title="~O~ptions")
    CheckBoxes(parent=box, x=1, y=1, width=34, height=2, items=["~C~ase sensitive", "~W~hole words"])
    return dialog
```

## Ominaisuudet

| Ominaisuus | Oletus | Mikä se on |
|---|---|---|
| `title` | `""` | Yläreunan teksti kaksi solua sisempänä, tyhjä kummallakin puolella; `~A~`-jakso piirretään pikanäppäimen värillä. Tyhjä: ei tekstiä. |

| Tyyliominaisuus | Oletus | Mikä se on |
|---|---|---|
| `border` | `single` | Kehyksen merkit: jokin kehysmerkistöistä (`single`, `double`...). |

Sen osat ovat `title` ja `shortcut`, joilla tyylitiedosto voi värittää tekstin ja sen merkityn kirjaimen.

## Katso myös

- [`GroupBox` kirjastoviitteessä](../../../reference/navml/widgets/dialog/group_box/group_box.md#groupbox)
- [Dialog](dialog.md), [CheckBoxes](check-boxes.md), [RadioButtons](radio-buttons.md)
- [Tyylitiedostot](../06-stylesheets.md)
