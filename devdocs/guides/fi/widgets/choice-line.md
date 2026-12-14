<!-- source: ff1567019586 -->
# ChoiceLine

Rivi, johon valitaan eikä koskaan kirjoiteta: sen teksti voi tulla vain kiinteästä luettelosta, jonka vieressä oleva
`▐↓▌`-painike avaa alas. Se näyttää [InputLine](input-line.md)-riviltä ja ottaa kohdistuksen samoin, joten
kirjoitusvirhettä ei voi syntyä. Useimmat valintaikkunat käyttävät sitä [ChoiceField](choice-field.md)-kentän
kautta, joka lisää tekstin ja painikkeen.

![Valintarivi, jossa on ”root”, ja sen avauspainike](../../en/widgets/shots/choice-line.svg)

## Merkintäkielellä

Luettelo kuuluu painikkeelle: se on `History`, jolle on annettu `choices` ja joka on linkitetty riviin:

```nml
from navml.widgets.dialog.choice_line import ChoiceLine
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.history import History
from navml.widgets.dialog.label import Label

#: Give a file to another user.
OwnerDialog(Dialog):
    modal_width: 40
    modal_height: 8
    title: "Owner"

    Label:
        x: 2
        y: 2
        width: 8
        text: "~O~wner"
        link: owner

    ChoiceLine:
        id: owner
        x: 11
        y: 2
        width: 24

    History:
        x: 35
        y: 2
        width: 3
        height: 1
        link: owner
        choices: ["root", "daemon", "www-data", "nobody"]
```

## Pythonilla

<!-- shot: 46x10 -->
```python
from navml.widgets.dialog.choice_line import ChoiceLine
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.history import History
from navml.widgets.dialog.label import Label


def example() -> Dialog:
    dialog = Dialog(title="Owner", modal_width=40, modal_height=8)
    owner = ChoiceLine(parent=dialog, x=11, y=2, width=24, value="root")
    History(parent=dialog, x=35, y=2, width=3, height=1, link=owner,
            choices=["root", "daemon", "www-data", "nobody"])
    Label(parent=dialog, x=2, y=2, width=8, text="~O~wner", link=owner)
    return dialog
```

`owner.drop()` avaa luettelon alas koodista; `owner.value` on valinta.

## Ominaisuudet

`ChoiceLine` ei lisää [InputLine](input-line.md)-luokan ominaisuuksiin mitään: `value` on teksti, joko jokin
painikkeen `choices`-arvoista tai se, millä se alustettiin. Luettelo on linkitetyn `History`-olion `choices`.

## Näppäimet

| Näppäin | Mitä se tekee |
|---|---|
| Mikä tahansa muu kuin alla olevat, Enter mukaan lukien | Avaa luettelon alas; tulostettava näppäin aloittaa myös sen haun, joten `ro` osuu kohtaan `root` |
| Tab, Shift+Tab, Esc, Alt+kirjain | Jätetään valintaikkunalle |
| Up, Down | Jätetään valintaikkunalle |

Myös napsautus avaa luettelon; liittäminen torjutaan. Avatussa luettelossa Enter tai kaksoisnapsautus ottaa kohdan,
ja Esc jättää rivin ennalleen.

## Katso myös

- [`ChoiceLine` kirjastoviitteessä](../../../reference/navml/widgets/dialog/choice_line/choice_line.md#choiceline)
- [ChoiceField](choice-field.md), [HistoryList](history-list.md), [DropDown](drop-down.md)
- [Valintaikkunat ja ohjausobjektit](../09-dialogs-and-controls.md)
