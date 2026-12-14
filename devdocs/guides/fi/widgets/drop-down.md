<!-- source: ea6e78e6edaf -->
# DropDown

Ruutu, jonka painike avaa alas valintaikkunan rivin päälle: kehystetty, varjon luova, valintaikkunan päälle
modaalisena asetettu, ja Esc, valinta tai sen ohi osuva napsautus sulkee sen taas. Se ei ole widget, jonka sijoitat,
vaan kanta, joka on yhteinen kirjaston kolmelle pudotusvalikolle -- [HistoryList](history-list.md) (luettelo),
[DateButton](date-button.md)-painikkeen `Calendar` (kuukausi) ja [TimeButton](time-button.md)-painikkeen `TimePicker`
(kellotaulu) -- sekä oman pudotusvalikkosi kanta.

![Valintakenttä, jonka käyttäjäluettelo on avattu alas valintaikkunan päälle](../../en/widgets/shots/drop-down.svg)

## Merkintäkielellä

Pudotusvalikkoa ei koskaan esitellä: sen avaava painike esitellään. Tässä [ChoiceField](choice-field.md)-kentän `▐↓▌`
avaa alas `choices`-arvojensa `HistoryList`-luettelon:

```nml
from navml.widgets.dialog.choice_field import ChoiceField
from navml.widgets.dialog.dialog import Dialog

#: Give a file to another user.
OwnerDialog(Dialog):
    modal_width: 40
    modal_height: 11
    title: "Owner"

    ChoiceField:
        id: owner
        y: 2
        anchors:
            left: 2
            right: 2
        label_text: "~O~wner"
        label_width: 8
        choices: ["root", "daemon", "www-data", "nobody", "backup"]
```

## Pythonilla

<!-- shot: 46x13 -->
```python
from navml.widgets.dialog.choice_field import ChoiceField
from navml.widgets.dialog.dialog import Dialog


def example() -> Dialog:
    dialog = Dialog(title="Owner", modal_width=40, modal_height=11)
    owner = ChoiceField(parent=dialog, x=2, y=2, width=36, label_text="~O~wner", label_width=8)
    owner.choices = ["root", "daemon", "www-data", "nobody", "backup"]
    owner.value = "www-data"
    dialog.owner = owner
    return dialog
```

`dialog.owner.entry.drop()` avaa sen alas koodista, kuten näppäin tai napsautus rivillä tekee.

## Oma pudotusvalikko

Sekoita `DropDown` mukaan näkymän luokan jälkeen, sijoita se `pin_rect`-metodilla näytön koordinaatteihin ja anna se
sovelluksen `overlay`-metodille. `close()` sulkee sen:

```python
from navkit.widget import Widget
from navml.widgets.dialog.drop_down import DropDown
from navml.widgets.dialog.list_viewer import ListViewer


class ColourList(ListViewer, DropDown):
    """The sixteen colour names, dropped under a line; Enter puts one in it."""

    def __init__(self, line: Widget, **kwargs) -> None:
        super().__init__(**kwargs)
        self.line = line

    async def choose(self) -> bool:
        if self.selected is not None:
            self.line.value = self.selected
        self.close()
        return True


def drop_colours(line: Widget) -> None:
    box = ColourList(line, items=["black", "blue", "green", "cyan"])
    x, y = line.offset()
    box.pin_rect(x + line.x - 1, y + line.y + 1, line.width + 2, 6)
    line.application.overlay(box)
```

## Ominaisuudet

| Ominaisuus | Oletus | Mikä se on |
|---|---|---|
| `close_on_outside_click` | `True` | Sulkeeko sen ulkopuolelle osuva napsautus sen, kuten Esc. |
| `shadow` | `True` | Luo ikkunan varjon (luokka-attribuutti). |

Se on modaalinen alusta asti: näppäimistö pysyy siinä, kunnes se sulkeutuu.

## Näppäimet

| Näppäin | Mitä se tekee |
|---|---|
| Esc | Sulkee sen valitsematta mitään |
| Enter, kaksoisnapsautus | Valitsee (näkymän oma `choose()`) |

Näkymän omat näppäimet tulevat ensin: `HistoryList` liikkuu nuolinäppäimillä ja hakee kirjoitettaessa.

## Katso myös

- [`DropDown` kirjastoviitteessä](../../../reference/navml/widgets/dialog/drop_down/drop_down.md#dropdown)
- [HistoryList](history-list.md), [ChoiceField](choice-field.md), [DateButton](date-button.md),
  [TimeButton](time-button.md)
- [Valintaikkunat ja ohjausobjektit](../09-dialogs-and-controls.md)
