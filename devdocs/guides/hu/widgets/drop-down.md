<!-- source: ea6e78e6edaf -->
# DropDown

A doboz, amelyet egy gomb egy párbeszédablak sora fölé legördít: keretes, árnyékot vet, modálisként a
párbeszédablak fölé kerül, és az Esc, egy választás vagy egy rajta kívüli kattintás ismét eltünteti. Nem olyan
widget, amelyet elhelyez, hanem a könyvtár három legördülő listájának közös alapja -- a [HistoryList](history-list.md)
(egy lista), a [DateButton](date-button.md) `Calendar`-ja (egy hónap) és a [TimeButton](time-button.md)
`TimePicker`-e (egy óralap) --, valamint egy saját legördülő listáé.

![Egy választómező, a felhasználók listája legördítve a párbeszédablak fölé](../../en/widgets/shots/drop-down.svg)

## A jelölőnyelvben

Legördülő listát sosem deklarál: azt a gombot deklarálja, amelyik legördíti. Itt egy
[ChoiceField](choice-field.md) `▐↓▌` gombja a `choices` értékeinek `HistoryList`-jét gördíti le:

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

## Pythonban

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

A `dialog.owner.entry.drop()` kódból gördíti le, ahogyan egy billentyű vagy egy kattintás a soron.

## Saját legördülő lista

Keverje be a `DropDown`-t a nézet után, amely a lista maga, helyezze el a `pin_rect` segítségével
képernyőkoordinátákban, és adja át az alkalmazás `overlay` metódusának. A `close()` tünteti el:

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

## Tulajdonságok

| Tulajdonság | Alapérték | Mi ez |
|---|---|---|
| `close_on_outside_click` | `True` | Bezárja-e egy rajta kívüli kattintás, ahogyan az Esc. |
| `shadow` | `True` | Ablakárnyékot vet (osztályattribútum). |

Kezdettől fogva modális: a billentyűzet benne marad, amíg be nem zárul.

## Billentyűk

| Billentyű | Mit csinál |
|---|---|
| Esc | Bezárja, semmit sem választva |
| Enter, dupla kattintás | Választás (a nézet saját `choose()` metódusa) |

A nézet saját billentyűi az elsők: egy `HistoryList` a nyilakkal mozog, és gépelés közben keres.

## Lásd még

- [`DropDown` a könyvtári referenciában](../../../reference/navml/widgets/dialog/drop_down/drop_down.md#dropdown)
- [HistoryList](history-list.md), [ChoiceField](choice-field.md), [DateButton](date-button.md),
  [TimeButton](time-button.md)
- [Párbeszédablakok és vezérlőelemek](../09-dialogs-and-controls.md)
