<!-- source: ea6e78e6edaf -->
# DropDown

Okienko, które przycisk rozwija nad wierszem okna dialogowego: w ramce, rzucające cień, nałożone na okno dialogowe
jako modalne i zamykane klawiszem Esc, wyborem albo kliknięciem poza nim. Nie jest to widżet, który się umieszcza,
lecz podstawa wspólna dla trzech list rozwijanych biblioteki -- [HistoryList](history-list.md) (lista), `Calendar`
z [DateButton](date-button.md) (miesiąc) i `TimePicker` z [TimeButton](time-button.md) (tarcza zegara) -- oraz
podstawa własnej.

![ChoiceField z listą użytkowników rozwiniętą nad oknem dialogowym](../../en/widgets/shots/drop-down.svg)

## W znacznikach

Listy rozwijanej nigdy się nie deklaruje: deklaruje się przycisk, który ją rozwija. Tutaj `▐↓▌` pola
[ChoiceField](choice-field.md) rozwija `HistoryList` z jego `choices`:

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

## W Pythonie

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

`dialog.owner.entry.drop()` rozwija ją z poziomu kodu, tak jak klawisz albo kliknięcie w wiersz.

## Własna lista rozwijana

Należy domieszać `DropDown` po widoku, którym jest, umieścić ją przez `pin_rect` we współrzędnych ekranu i przekazać
do `overlay` aplikacji. `close()` ją zamyka:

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

## Właściwości

| Właściwość | Domyślnie | Co to jest |
|---|---|---|
| `close_on_outside_click` | `True` | Czy kliknięcie poza nią ją zamyka, tak jak Esc. |
| `shadow` | `True` | Rzuca cień okna (atrybut klasy). |

Jest modalna od początku: klawiatura zostaje w niej, dopóki się nie zamknie.

## Klawisze

| Klawisz | Co robi |
|---|---|
| Esc | Zamyka ją bez wyboru |
| Enter, dwuklik | Wybiera (własne `choose()` widoku) |

Własne klawisze widoku mają pierwszeństwo: `HistoryList` porusza się strzałkami i wyszukuje w trakcie pisania.

## Zobacz też

- [`DropDown` w dokumentacji biblioteki](../../../reference/navml/widgets/dialog/drop_down/drop_down.md#dropdown)
- [HistoryList](history-list.md), [ChoiceField](choice-field.md), [DateButton](date-button.md),
  [TimeButton](time-button.md)
- [Okna dialogowe i kontrolki](../09-dialogs-and-controls.md)
